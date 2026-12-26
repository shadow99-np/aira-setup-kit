#!/usr/bin/env python3
"""Fast phone control: ONE process, ONE tunnel connection, batched actions,
compact output. No screenshot unless asked. Usage:
  phone.py health
  phone.py observe [maxlabels]
  phone.py actions '<json steps array>'
  phone.py tap-text "Label" | tap-desc "Label" | tap-xy X Y
  phone.py yt-search "query"
  phone.py open com.package.name
  phone.py caption "text" [ms] [pill|bubble|big|typewriter]
  phone.py presence <state> [corner tr|tl|br|bl] [size s|m|l]
      states: idle working thinking sleeping celebrate pout love wave dance
              happy jealous embarrassed angry proud surprised off
  phone.py react <happy|proud|embarrassed|angry|jealous|sleepy|love|
                  surprised|thinking> ["line"] [ms]
  phone.py task "Title" "step1|step2|step3" [current] [--done]
  phone.py task-clear
  phone.py popup <chibi|caption|bubble|reaction|call> ["text"]
                 [--emotion happy] [--reason "..."]
      (through Boss's pop-up gate: mode/quiet hours/caps/DND;
       returns allowed:false + reason when blocked)
  phone.py play <tool> [x y] [--text T] [--emoji E] [--ms N]
      [--from N] [--color #RRGGBB] [--size N] [--r N] [--w N] [--h N]
      [--x2 N] [--y2 N] [--points "x,y;x,y;..."]
      tools: heart star sparkles confetti hearts-rain fireworks
      paw-trail boop sticker bubble circle arrow check cross spiral
      highlight underline countdown border-pulse pet
      (pet = pet chibi Aira: phone.py play pet [--intensity 0.9])
  phone.py affection
  phone.py inbox | inbox-ack <id> | inbox-clear
  phone.py notifications | notifications-clear
  phone.py stop
  phone.py shizuku-status
  phone.py shizuku-shell "<cmd>" [timeoutMs]
      (Boss-directed shell via Shizuku main engine; destructive
       commands only on Boss's explicit instruction; NEVER use to
       auto-approve Meta approval/consent/payment cards)
  phone.py shizuku-ops '<json ops array>' [timeoutMs]
      ops: tap swipe keyevent text am_start force_stop broadcast
           pm_list pm_install pm_uninstall pm_grant pm_revoke
           pm_clear appops_get appops_set settings_get settings_put
           svc notification dumpsys screencap wm_size wm_density
           ime deviceidle_whitelist shell
  phone.py shizuku-heal
  phone.py explain --text "Label" --title "T" --body "long text" [--ms N]
  phone.py explain --desc "Label" --title "T" --body "long text"
  phone.py explain --bounds L,T,R,B --title "T" --body "long text"
      Highlight & Explain AI Mode: spotlight block + glass card
      with long explanation. Workflow: observe -> pick element
      -> explain with Aira-written text. --ms 0 = sticky.
  phone.py explain-tour tour.json [--ms N]
      tour.json: {"steps":[{"text"|"desc"|"bounds","title","body"}]}
      Boss taps Next/Back; spotlight morphs between steps.
  phone.py explain-scan scan.json [--title "T"] [--ms N]
      scan.json: {"items":[{"text"|"desc"|"bounds","label"}]}
      Numbered badges + legend card.
  phone.py explain-clear
  phone.py calldiag-status|calldiag-prepare|calldiag-probe|calldiag-rollback
  phone.py calldiag-test <answer|reject|disconnect>
  phone.py calldiag-dial <number>
  phone.py calldiag-audio [direct|redirect|both] [seconds] ["speak text"]
  phone.py calldiag-verdict <key> <verified|partial|unsupported|needs_retest> "detail"
  phone.py secretary-status
  phone.py secretary-settings '<json>'
  phone.py secretary-call <number|contact> "objective" [template]
  phone.py secretary-transcript
  phone.py secretary-instruct "private instruction"
  phone.py secretary-control <pause|resume|takeover|end>
  phone.py secretary-brain-pending
  phone.py secretary-brain-reply "reply text"
  phone.py saved-tasks
  phone.py saved-task-save "name" "instruction with {{blanks}}"
  phone.py saved-task-run "name" '<json values>'
  phone.py saved-task-delete "name"
  phone.py capsule
"""
import json, os, socket, sys, time
from urllib.parse import urlparse

PHONE = "<PHONE_TAILNET_IP>:8765"
T0 = time.time()

class Tunnel:
    def __init__(self):
        proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy") or ""
        u = urlparse(proxy)
        host, port = u.hostname, 3130  # Muse tailnet tunnel port
        self.sock = socket.create_connection((host, port), timeout=20)
        self.sock.sendall(f"CONNECT {PHONE} HTTP/1.1\r\nHost: {PHONE}\r\n\r\n".encode())
        buf = b""
        while b"\r\n\r\n" not in buf:
            chunk = self.sock.recv(4096)
            if not chunk:
                raise IOError("proxy closed during CONNECT")
            buf += chunk
        head, _, rest = buf.partition(b"\r\n\r\n")
        if b" 200" not in head.split(b"\r\n")[0]:
            raise IOError(f"CONNECT failed: {head.splitlines()[0]!r}")
        self.buf = rest

    def req(self, method, path, body=None):
        data = json.dumps(body).encode() if body is not None else b""
        head = (f"{method} {path} HTTP/1.1\r\nHost: {PHONE}\r\n"
                f"Content-Type: application/json\r\nContent-Length: {len(data)}\r\n\r\n").encode()
        self.sock.sendall(head + data)
        buf = self.buf
        while b"\r\n\r\n" not in buf:
            chunk = self.sock.recv(65536)
            if not chunk:
                raise IOError("phone closed connection")
            buf += chunk
        head, _, buf = buf.partition(b"\r\n\r\n")
        length = 0
        for line in head.split(b"\r\n")[1:]:
            if line.lower().startswith(b"content-length:"):
                length = int(line.split(b":")[1])
        while len(buf) < length:
            chunk = self.sock.recv(65536)
            if not chunk:
                break
            buf += chunk
        self.buf = buf[length:]
        raw = buf[:length]
        try:
            return json.loads(raw)
        except Exception:
            return {"raw": raw[:200].decode(errors="replace")}

def labels(obs, n=14):
    out = []
    for node in obs.get("nodes") or []:
        lab = node.get("t") or node.get("d")
        if lab and lab not in out:
            out.append(lab[:80])
        if len(out) >= n:
            break
    return out

def done(obj):
    obj["secs"] = round(time.time() - T0, 2)
    print(json.dumps(obj, ensure_ascii=False))

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "health"
    t = Tunnel()
    if cmd == "health":
        done(t.req("GET", "/health"))
    elif cmd == "observe":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 14
        obs = t.req("GET", "/observe?shot=0&nodes=80")
        done({"package": obs.get("package"), "labels": labels(obs, n)})
    elif cmd == "actions":
        steps = json.loads(sys.argv[2])
        r = t.req("POST", "/actions", {"steps": steps, "stopOnError": False})
        done({"ok": r.get("ok"), "steps": [
            {"a": s.get("action"), "ok": s.get("ok"), "ms": s.get("ms")}
            for s in r.get("results") or []]})
    elif cmd in ("tap-text", "tap-desc"):
        key = "text" if cmd == "tap-text" else "desc"
        done(t.req("POST", "/tap", {key: sys.argv[2]}))
    elif cmd == "tap-xy":
        done(t.req("POST", "/tap", {"x": float(sys.argv[2]), "y": float(sys.argv[3])}))
    elif cmd == "open":
        done(t.req("POST", "/open", {"package": sys.argv[2]}))
    elif cmd == "ig-send":
        # Thread already open. Boss's instruction is approval: type+send in
        # ONE batch, no check in between; verify once after.
        steps=[{"tap":{"text":"Message..."},"settleMs":600},
               {"type":{"text":sys.argv[2]},"settleMs":400},
               {"tap":{"desc":"Send"},"settleMs":1500}]
        r=t.req("POST","/actions",{"steps":steps,"stopOnError":True})
        obs=t.req("GET","/observe?shot=0&nodes=40")
        done({"ok":r.get("ok"),"sent":sys.argv[2] in labels(obs,40),
              "field_cleared":"Message..." in labels(obs,40)})
    elif cmd == "caption":  # v4.3+; style v4.5-dev
        body={"text":sys.argv[2],
              "ms":int(sys.argv[3]) if len(sys.argv)>3 else 2500}
        if len(sys.argv)>4: body["style"]=sys.argv[4]
        done(t.req("POST","/caption",body))
    elif cmd == "paw":  # v4.3+
        done(t.req("POST","/paw",{"x":float(sys.argv[2]),"y":float(sys.argv[3])}))
    elif cmd == "presence":  # animated chibi v4.5-dev
        body={"state":sys.argv[2]}
        for a in sys.argv[3:]:
            if a in ("tr","tl","br","bl"): body["corner"]=a
            elif a in ("s","m","l"): body["size"]=a
        done(t.req("POST","/presence",body))
    elif cmd == "play":  # playground tools v4.5-dev, fire-and-forget
        body={"tool":sys.argv[2]}
        args=sys.argv[3:]; i=0; nums=[]
        while i < len(args):
            a=args[i]
            if a.startswith("--") and i+1 < len(args):
                k,v=a[2:],args[i+1]; i+=2
                if k=="points":
                    body["points"]=[{"x":float(p.split(",")[0]),
                                     "y":float(p.split(",")[1])}
                                    for p in v.split(";") if "," in p]
                elif k in ("text","emoji","color"):
                    body[k]=v
                elif k in ("ms","from"):
                    body[k]=int(v)
                else:
                    body[k]=float(v)
            else:
                nums.append(float(a)); i+=1
        if len(nums)>=2: body["x"],body["y"]=nums[0],nums[1]
        if len(nums)>=4: body["x2"],body["y2"]=nums[2],nums[3]
        done(t.req("POST","/play",body))
    elif cmd == "react":  # reaction presets overnight batch
        body={"emotion":sys.argv[2]}
        if len(sys.argv)>3 and not sys.argv[3].isdigit():
            body["text"]=sys.argv[3]
        for a in sys.argv[3:]:
            if a.isdigit(): body["ms"]=int(a)
        done(t.req("POST","/react",body))
    elif cmd == "task":  # task checklist card overnight batch
        steps=[x.strip() for x in sys.argv[3].split("|") if x.strip()] \
            if len(sys.argv)>3 else []
        body={"title":sys.argv[2],"steps":steps,"current":0,"done":False}
        for a in sys.argv[4:]:
            if a=="--done": body["done"]=True
            elif a.isdigit(): body["current"]=int(a)
        if body["done"]: body["current"]=len(steps)
        done(t.req("POST","/task",body))
    elif cmd == "task-clear":
        done(t.req("POST","/task/clear",{}))
    elif cmd == "popup":  # proactive presence through Boss's gate
        body={"kind":sys.argv[2]}
        args=sys.argv[3:]; i=0
        while i < len(args):
            a=args[i]
            if a in ("--emotion","--reason") and i+1 < len(args):
                body[a[2:]]=args[i+1]; i+=2
            else:
                body["text"]=a; i+=1
        done(t.req("POST","/popup",body))
    elif cmd == "affection":  # chibi petting v4.5-dev
        done(t.req("GET", "/affection"))
    elif cmd == "inbox":  # Share-to-Aira pickup v4.5-dev
        r=t.req("GET","/inbox")
        done({"ok":r.get("ok"),"count":r.get("count"),
              "items":[{"id":i.get("id"),"type":i.get("type"),
                        "action":i.get("action"),
                        "text":(i.get("text") or "")[:120],
                        "file":i.get("fileName")}
                       for i in r.get("items") or []]})
    elif cmd == "inbox-ack":
        done(t.req("POST","/inbox/ack",{"id":sys.argv[2]}))
    elif cmd == "inbox-clear":
        done(t.req("POST","/inbox/clear",{}))
    elif cmd == "notifications":  # triage buffer v4.5-dev
        r=t.req("GET","/notifications")
        done({"ok":r.get("ok"),"listener":r.get("listener"),
              "count":r.get("count"),
              "items":[{"app":i.get("app"),"title":i.get("title"),
                        "snippet":i.get("snippet")}
                       for i in (r.get("items") or [])[-10:]]})
    elif cmd == "notifications-clear":
        done(t.req("POST","/notifications/clear",{}))
    elif cmd == "stop":  # kill switch v4.5-dev
        done(t.req("POST","/stop",{}))
    elif cmd == "shizuku-status":  # Shizuku main engine
        done(t.req("GET","/shizuku/status"))
    elif cmd == "shizuku-shell":
        body={"cmd":sys.argv[2]}
        if len(sys.argv)>3: body["timeoutMs"]=int(sys.argv[3])
        done(t.req("POST","/shizuku/shell",body))
    elif cmd == "shizuku-ops":
        body={"ops":json.loads(sys.argv[2])}
        if len(sys.argv)>3: body["timeoutMs"]=int(sys.argv[3])
        done(t.req("POST","/shizuku/ops",body))
    elif cmd == "shizuku-heal":
        done(t.req("POST","/shizuku/heal",{}))
    elif cmd == "explain":  # Highlight & Explain AI Mode
        body={}; args=sys.argv[2:]; i=0
        while i < len(args):
            a=args[i]
            if a in ("--text","--desc","--title","--body","--bounds","--ms") \
                    and i+1 < len(args):
                k,v=a[2:],args[i+1]; i+=2
                if k=="bounds":
                    l,tt,r,b=[int(x) for x in v.split(",")]
                    body["bounds"]={"l":l,"t":tt,"r":r,"b":b}
                elif k=="ms":
                    body["ms"]=int(v)
                else:
                    body[k]=v
            else:
                i+=1
        done(t.req("POST","/explain",body))
    elif cmd in ("explain-tour","explain-scan"):
        with open(sys.argv[2]) as f:
            body=json.load(f)
        args=sys.argv[3:]; i=0
        while i < len(args):
            a=args[i]
            if a in ("--title","--ms") and i+1 < len(args):
                body[a[2:]]=int(args[i+1]) if a=="--ms" else args[i+1]
                i+=2
            else:
                i+=1
        path="/explain/tour" if cmd=="explain-tour" else "/explain/scan"
        done(t.req("POST",path,body))
    elif cmd == "explain-clear":
        done(t.req("POST","/explain/clear",{}))
    elif cmd == "calldiag-status":
        done(t.req("GET","/calldiag/status"))
    elif cmd == "calldiag-prepare":
        done(t.req("POST","/calldiag/prepare",{}))
    elif cmd == "calldiag-probe":
        done(t.req("POST","/calldiag/probe",{}))
    elif cmd == "calldiag-rollback":
        done(t.req("POST","/calldiag/rollback",{}))
    elif cmd == "calldiag-test":
        done(t.req("POST","/calldiag/test",{"action":sys.argv[2]}))
    elif cmd == "calldiag-dial":
        done(t.req("POST","/calldiag/test",
                   {"action":"dial","number":sys.argv[2]}))
    elif cmd == "calldiag-audio":
        body={"action":"audio",
              "route":sys.argv[2] if len(sys.argv)>2 else "direct",
              "seconds":int(sys.argv[3]) if len(sys.argv)>3 else 10}
        if len(sys.argv)>4: body["speak"]=sys.argv[4]
        done(t.req("POST","/calldiag/test",body))
    elif cmd == "calldiag-verdict":
        done(t.req("POST","/calldiag/test",
                   {"action":"verdict","key":sys.argv[2],
                    "status":sys.argv[3],
                    "detail":sys.argv[4] if len(sys.argv)>4 else ""}))
    elif cmd == "secretary-status":
        done(t.req("GET","/secretary/status"))
    elif cmd == "secretary-settings":
        done(t.req("POST","/secretary/settings",json.loads(sys.argv[2])))
    elif cmd == "secretary-call":
        body={"number":sys.argv[2],"objective":sys.argv[3]}
        if len(sys.argv)>4: body["template"]=sys.argv[4]
        done(t.req("POST","/secretary/call",body))
    elif cmd == "secretary-transcript":
        done(t.req("GET","/secretary/transcript"))
    elif cmd == "secretary-instruct":
        done(t.req("POST","/secretary/instruct",{"text":sys.argv[2]}))
    elif cmd == "secretary-control":
        done(t.req("POST","/secretary/control",{"action":sys.argv[2]}))
    elif cmd == "secretary-brain-pending":
        done(t.req("GET","/secretary/brain-pending"))
    elif cmd == "secretary-brain-reply":
        done(t.req("POST","/secretary/brain-reply",{"text":sys.argv[2]}))
    elif cmd == "saved-tasks":
        done(t.req("GET","/saved-tasks"))
    elif cmd == "saved-task-save":
        done(t.req("POST","/saved-tasks",
                   {"name":sys.argv[2],"instruction":sys.argv[3]}))
    elif cmd == "saved-task-run":
        values=json.loads(sys.argv[3]) if len(sys.argv)>3 else {}
        done(t.req("POST","/saved-tasks/run",
                   {"name":sys.argv[2],"values":values}))
    elif cmd == "saved-task-delete":
        done(t.req("POST","/saved-tasks/delete",{"name":sys.argv[2]}))
    elif cmd == "capsule":
        done(t.req("POST","/capsule",{}))
    elif cmd == "draw-heart":  # v4.3+ silly heart centre-screen
        import math
        cx,cy,sc=540,1050,17
        pts=[{"x":round(cx+sc*16*math.sin(a)**3),
              "y":round(cy-sc*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a)))}
             for a in [i*2*math.pi/60 for i in range(61)]]
        done(t.req("POST","/draw",{"strokes":[pts],"color":"#FF6FA5","width":12,"ms":3500}))
    elif cmd == "yt-search":
        q = sys.argv[2]
        obs = t.req("GET", "/observe?shot=0&nodes=40")
        pkg = obs.get("package")
        labs = labels(obs, 40)
        steps = []
        if pkg != "com.google.android.youtube":
            steps.append({"open": {"package": "com.google.android.youtube"}, "settleMs": 2000})
            steps.append({"tap": {"desc": "Search"}, "settleMs": 650})
        elif "Search" in labs:
            steps.append({"tap": {"desc": "Search"}, "settleMs": 650})
        else:  # already on search/results: tap the query field
            steps.append({"tap": {"x": 450, "y": 168}, "settleMs": 500})
        steps.append({"type": {"text": q}, "settleMs": 300})
        steps.append({"tap": {"x": 1005, "y": 2255}, "settleMs": 1600})  # keyboard search key
        r = t.req("POST", "/actions", {"steps": steps, "stopOnError": True})
        obs = t.req("GET", "/observe?shot=0&nodes=60")
        done({"ok": r.get("ok"), "package": obs.get("package"),
              "steps": [{"a": s.get("action"), "ok": s.get("ok")} for s in r.get("results") or []],
              "top": labels(obs, 10)})
    else:
        print(__doc__); sys.exit(2)

if __name__ == "__main__":
    main()
