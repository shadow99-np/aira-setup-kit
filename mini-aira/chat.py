#!/usr/bin/env python3
"""Mini-Aira chat CLI. Talks to local llama-server on 127.0.0.1:8091.
Usage: chat.py ["one message"]   (no arg = interactive, /quit to exit, /plan <task> dry-run)

Recall fix (26 Dec 2026): the 2B model had full history but role-played
actions instead of recalling Boss's words, and its own invented replies
polluted the thread. Fix is app-side, deterministic, no extra model:
  1. Pinned "conversation notes": Boss's own statement turns, verbatim,
     extracted by rule (no LLM), capped. Injected ONLY on recall
     questions, on a clean wire (system + question + notes, no chat
     thread) so the model's invented replies/distractors can't be
     parroted. Normal turns send plain history (KV-cache friendly).
  2. Grounding rule in soul-prompt.txt: recall answers come only from
     notes/history; never invent actions; newest correction wins.
  3. Recall questions run at low temperature.
Phone-feasible: a few regexes + string joins per turn.
"""
import json, os, re, sys, time, urllib.request
BASE = "http://127.0.0.1:8091"
HERE = os.path.dirname(os.path.abspath(__file__))
SOUL = open(os.path.join(HERE, "soul-prompt.txt")).read()
FACTS = open(os.path.join(HERE, "facts-snapshot.txt")).read()
SYSTEM = {"role": "system", "content": SOUL + "\n" + FACTS}
history = [dict(SYSTEM)]
last_timing = {}

# --- conversation notes (deterministic extraction) -------------------------
MAX_NOTES = 8            # pinned statements kept
MAX_NOTE_CHARS = 180     # per statement
MAX_NOTES_CHARS = 1100   # total block cap (~280 tokens worst case)
_CORRECTION = re.compile(r"\b(actually|instead|change that|no,|not .{0,30} but|correction|scratch that)\b", re.I)
_QUESTION_START = re.compile(r"^(what|who|when|where|why|how|which|can|could|do|does|did|is|are|will|would|should)\b", re.I)
_RECALL = re.compile(r"\b(what was my|what did i|what do i|remind me|my plan|earlier|before|prefer|remember|we do first|need to do|supposed to)\b", re.I)

def extract_notes(hist):
    """Boss's statement turns, verbatim, oldest->newest. Questions and
    one-word acks are skipped; corrections are tagged so newest wins."""
    notes = []
    for m in hist:
        if m["role"] != "user":
            continue
        t = " ".join(str(m["content"]).split())
        if len(t) < 12:
            continue
        if t.endswith("?") and _QUESTION_START.match(t):
            continue  # pure question, not a stated fact/plan
        tag = "[CORRECTION] " if _CORRECTION.search(t) else ""
        notes.append(tag + t[:MAX_NOTE_CHARS])
    notes = notes[-MAX_NOTES:]
    while notes and sum(len(n) for n in notes) > MAX_NOTES_CHARS:
        notes.pop(0)
    return notes

def is_recall(text):
    """Recall question = question form + recall keywords. A statement like
    'I prefer X' is not recall and must not trigger notes/low temperature."""
    t = text.strip()
    question = t.endswith("?") or re.match(r"^(remind me|tell me|what|which|who|when)\b", t, re.I)
    return bool(question and _RECALL.search(t))

def notes_block(hist):
    notes = extract_notes(hist)
    if not notes:
        return ("\n\n[Conversation notes: nothing stated yet. If Boss asks "
                "what he said or planned, say you don't have it noted.]")
    lines = "\n".join(f"- Boss said: \"{n}\"" for n in notes)
    return ("\n\n[Conversation notes — Boss's own words, oldest first; "
            "[CORRECTION] beats earlier notes:]\n" + lines +
            "\nAnswer directly in 1-2 short sentences using only Boss's "
            "words above. State the plan/preference itself, including what "
            "comes first if he said so. Do not describe actions you will "
            "take, do not ask a question back, do not add details he did "
            "not state. If the notes do not mention the thing asked about, "
            "say you don't have it noted, even if other notes exist.")

def reset():
    history.clear(); history.append(dict(SYSTEM))

def ask(text, schema=None, max_tokens=220, temperature=None):
    history.append({"role": "user", "content": text})
    recall = schema is None and is_recall(text)
    if temperature is None:
        temperature = 0.2 if recall else 0.6
    if recall:
        # Recall wire: system + question + pinned notes only. Dropping the
        # chat thread removes the model's own invented replies and
        # distractor Q&A, which were what it parroted instead of recalling.
        # Notes are NOT injected on normal turns: v1 did that and the model
        # parroted notes instead of answering, and the changing wire text
        # broke prefix KV-cache reuse (warm TTFT ~9s vs ~2s).
        wire = [dict(SYSTEM), {"role": "user", "content": text + notes_block(history[:-1])}]
    else:
        wire = [dict(m) for m in history]
    body = {"messages": wire, "max_tokens": max_tokens, "temperature": temperature,
            "stream": True, "stream_options": {"include_usage": True},
            "chat_template_kwargs": {"enable_thinking": False}}
    if schema:
        body["response_format"] = {"type": "json_schema",
            "json_schema": {"name": "plan", "strict": True, "schema": schema}}
    req = urllib.request.Request(BASE + "/v1/chat/completions",
        data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    out = ""; t0 = time.time(); first = None; usage = {}
    with urllib.request.urlopen(req, timeout=600) as r:
        for raw in r:
            line = raw.decode().strip()
            if not line.startswith("data:"): continue
            data = line[5:].strip()
            if data == "[DONE]": break
            c = json.loads(data)
            if c.get("usage"): usage = c["usage"]
            piece = (c.get("choices") or [{}])[0].get("delta", {}).get("content") or ""
            if piece and first is None: first = time.time() - t0
            out += piece; sys.stdout.write(piece); sys.stdout.flush()
    print()
    total = time.time() - t0
    gen = usage.get("completion_tokens")
    last_timing.clear(); last_timing.update({
        "ttft_s": round(first, 2) if first else None, "total_s": round(total, 2),
        "prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": gen,
        "gen_tok_s": round(gen / (total - first), 1) if gen and first and total > first else None,
        "temperature": temperature})
    history.append({"role": "assistant", "content": out})
    return out

PLAN_SCHEMA = {"type": "object", "properties": {
    "goal": {"type": "string"},
    "actions": {"type": "array", "items": {"type": "object", "properties": {
        "type": {"type": "string", "enum": ["open","tap_text","tap_desc","type","enter","global","wait","observe","caption"]},
        "arg": {"type": "string"}}, "required": ["type","arg"], "additionalProperties": False}},
    "verify": {"type": "string"}},
  "required": ["goal","actions","verify"], "additionalProperties": False}

def plan(task):
    """Dry-run Hey Aira /actions JSON. Never executes."""
    saved = list(history)
    history.clear(); history.append({"role": "system", "content":
        "You are Aira's Hey Aira action planner. Output JSON plan only, max 8 actions, verify once at end. "
        "Packages: YouTube com.google.android.youtube, Instagram com.instagram.android, WhatsApp com.whatsapp, Telegram org.telegram.messenger, Chrome com.android.chrome, Spotify com.spotify.music. "
        'Example for "Search triggered insaan on YouTube": '
        '{"goal":"Search YouTube","actions":[{"type":"open","arg":"com.google.android.youtube"},{"type":"tap_desc","arg":"Search"},{"type":"type","arg":"triggered insaan"},{"type":"enter","arg":""},{"type":"observe","arg":""}],"verify":"Results show Triggered Insaan channel"}'})
    out = ask(task, schema=PLAN_SCHEMA, max_tokens=400, temperature=0.2)
    try:
        parsed = json.loads(out)
        print("\n--- Hey Aira /actions dry-run payload (NOT executed) ---")
        print(json.dumps({"actions": parsed["actions"], "observe": True}, indent=1))
        print("Verify:", parsed.get("verify"))
    except Exception as e:
        print("plan parse failed:", e)
    history.clear(); history.extend(saved)

if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "/plan":
        plan(" ".join(args[1:]))
    elif args:
        ask(" ".join(args))
    else:
        print("Mini-Aira local chat. /plan <task> = dry-run action plan, /quit = exit")
        while True:
            try: line = input("Boss> ").strip()
            except (EOFError, KeyboardInterrupt): break
            if not line: continue
            if line == "/quit": break
            if line.startswith("/plan "): plan(line[6:])
            else: ask(line)
