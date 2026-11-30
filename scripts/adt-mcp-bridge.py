import json, os, re, sys, threading, urllib.request, urllib.error
# Puente stdio <-> HTTP: Codex <-> ADT MCP Server de SAP (lee el token vigente de VS Code en cada llamada)
S = os.path.join(os.environ["APPDATA"], "Code", "User", "settings.json")
st, lock = {"sid": None, "init": None}, threading.Lock()
def cfg():
    t = open(S, encoding="utf-8").read()
    t = re.sub(r"^\s*//.*$", "", t, flags=re.M); t = re.sub(r",(\s*[}\]])", r"\1", t)
    c = json.loads(t)
    return f"http://localhost:{c.get('adt.mcpServer.port', 2236)}/mcp", c.get("adt.mcpServer.token", "")
def post(msg, sid=True):
    url, tok = cfg()
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "Authorization": "Bearer " + tok}
    if sid and st["sid"]: h["Mcp-Session-Id"] = st["sid"]
    with urllib.request.urlopen(urllib.request.Request(url, json.dumps(msg).encode(), h), timeout=300) as r:
        st["sid"] = r.headers.get("Mcp-Session-Id") or st["sid"]
        body, ct = r.read().decode("utf-8"), r.headers.get("Content-Type", "")
    if not body.strip(): return []
    if "event-stream" in ct:
        return [json.loads(l[5:]) for l in body.splitlines() if l.startswith("data:") and l[5:].strip()]
    d = json.loads(body); return d if isinstance(d, list) else [d]
def out(m):
    with lock: sys.stdout.write(json.dumps(m, ensure_ascii=False) + "\n"); sys.stdout.flush()
def handle(m):
    try:
        try: rs = post(m)
        except urllib.error.HTTPError as e:   # sesión vencida: se reabre
            if e.code not in (400, 404) or not st["init"]: raise
            st["sid"] = None; post(dict(st["init"], id="reinit"), False)
            post({"jsonrpc": "2.0", "method": "notifications/initialized"}); rs = post(m)
        for r in rs: out(r)
    except Exception as e:
        if "id" in m: out({"jsonrpc": "2.0", "id": m["id"], "error": {
                       "code": -32000, "message": f"ADT MCP Server no disponible: {e}"}})
sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8", newline="\n")
for line in sys.stdin:
    if not line.strip(): continue
    m = json.loads(line)
    if m.get("method") == "initialize": st["init"] = m; handle(m)
    else: threading.Thread(target=handle, args=(m,), daemon=True).start()
