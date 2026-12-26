#!/usr/bin/env python3
"""MCP facade over Hey Aira's tailnet command server.

Lets any MCP-capable AI tool Boss uses hand Aira phone work,
authenticated by the existing tailnet/token gate (phone.py
tunnel). Stdio JSON-RPC 2.0, tools/list + tools/call only.
No new network exposure: this process talks to the phone the
same way phone.py does; run it locally / over Tailscale only.

Tools: health, observe, actions, caption, saved_tasks,
saved_task_run, secretary_status, secretary_call,
calldiag_status. Destructive/shell tools are deliberately
NOT exposed here.
"""
import json
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from phone import Tunnel  # noqa: E402

TOOLS = [
    {"name": "health", "description": "Hey Aira health/status",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "observe", "description": "Compact screen labels",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "actions",
     "description": "Batched phone actions (tap/type/open/...)",
     "inputSchema": {"type": "object", "properties": {
         "steps": {"type": "array"}}, "required": ["steps"]}},
    {"name": "caption", "description": "Show caption on Boss's phone",
     "inputSchema": {"type": "object", "properties": {
         "text": {"type": "string"}}, "required": ["text"]}},
    {"name": "saved_tasks", "description": "List saved tasks",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "saved_task_run", "description": "Run a saved task",
     "inputSchema": {"type": "object", "properties": {
         "name": {"type": "string"},
         "values": {"type": "object"}}, "required": ["name"]}},
    {"name": "secretary_status",
     "description": "Aira secretary settings/session/gate",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "secretary_call",
     "description": "Outgoing goal call (diagnostic-gated)",
     "inputSchema": {"type": "object", "properties": {
         "number": {"type": "string"},
         "objective": {"type": "string"}},
      "required": ["number", "objective"]}},
    {"name": "calldiag_status",
     "description": "SIM call diagnostic verdicts",
     "inputSchema": {"type": "object", "properties": {}}},
]


def call_tool(name, args):
    t = Tunnel()
    if name == "health":
        return t.req("GET", "/health")
    if name == "observe":
        return t.req("GET", "/observe?shot=0&nodes=80")
    if name == "actions":
        return t.req("POST", "/actions",
                     {"steps": args.get("steps") or [],
                      "stopOnError": False})
    if name == "caption":
        return t.req("POST", "/caption",
                     {"text": args.get("text", ""), "ms": 3000})
    if name == "saved_tasks":
        return t.req("GET", "/saved-tasks")
    if name == "saved_task_run":
        return t.req("POST", "/saved-tasks/run",
                     {"name": args.get("name", ""),
                      "values": args.get("values") or {}})
    if name == "secretary_status":
        return t.req("GET", "/secretary/status")
    if name == "secretary_call":
        return t.req("POST", "/secretary/call",
                     {"number": args.get("number", ""),
                      "objective": args.get("objective", "")})
    if name == "calldiag_status":
        return t.req("GET", "/calldiag/status")
    return {"ok": False, "error": f"unknown tool {name}"}


def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            continue
        method = req.get("method")
        rid = req.get("id")
        if method == "initialize":
            result = {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "aira-phone",
                               "version": "0.4.5-dev"},
            }
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            params = req.get("params") or {}
            try:
                out = call_tool(params.get("name", ""),
                                params.get("arguments") or {})
            except Exception as e:  # phone unreachable etc.
                out = {"ok": False, "error": str(e)}
            result = {"content": [{
                "type": "text",
                "text": json.dumps(out, ensure_ascii=False)}]}
        elif method == "ping":
            result = {}
        else:
            if rid is None:
                continue
            print(json.dumps({
                "jsonrpc": "2.0", "id": rid,
                "error": {"code": -32601,
                          "message": f"unknown method {method}"}}),
                flush=True)
            continue
        if rid is not None:
            print(json.dumps({"jsonrpc": "2.0", "id": rid,
                              "result": result}), flush=True)


if __name__ == "__main__":
    main()
