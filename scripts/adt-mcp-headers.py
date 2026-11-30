import json, os, re
settings = os.path.join(os.environ["APPDATA"], "Code", "User", "settings.json")
text = open(settings, encoding="utf-8").read()
text = re.sub(r"^\s*//.*$", "", text, flags=re.M)      # quita comentarios
text = re.sub(r",(\s*[}\]])", r"\1", text)             # quita comas finales
token = json.loads(text).get("adt.mcpServer.token", "")
print(json.dumps({"Authorization": f"Bearer {token}"}))
