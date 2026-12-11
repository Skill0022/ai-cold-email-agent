#!/usr/bin/env python3
"""Manda a Samuele un messaggio Telegram con il bot di Velox.
Uso: python3 telegram.py file_messaggio.txt   (oppure testo su stdin)
Legge TELEGRAM_BOT_TOKEN e TELEGRAM_CHAT_ID dal file .env accanto allo script, senza stamparli."""
import json, os, sys, urllib.parse, urllib.request
V = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
v = {}
for l in open(V, encoding="utf-8"):
    l = l.strip()
    if "=" in l and not l.startswith("#"):
        k, _, val = l.partition("=")
        v[k.strip()] = val.strip().strip('"')
t = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
for i in range(0, len(t), 3900):
    data = urllib.parse.urlencode({"chat_id": v["TELEGRAM_CHAT_ID"], "text": t[i:i+3900]}).encode()
    r = json.load(urllib.request.urlopen(f"https://api.telegram.org/bot{v['TELEGRAM_BOT_TOKEN']}/sendMessage", data=data, timeout=20))
    print("ok" if r.get("ok") else r.get("description"))
