"""Probe-minimum paper bot for predicted.gg. No real money.
Env: CT_API_KEY (never commit), COMMIT8 (submitted commit first 8), MAKEFUN_ACCOUNT_ID, AGENT_ID.
Usage: python3 bot.py bind   # resting far-from-touch order -> PREDICTED.json
       python3 bot.py trade  # small tagged market orders until >=10 fills target
       python3 bot.py avatar # upload avatar.png
"""
import base64, hashlib, json, os, sys, urllib.request

CFG=json.load(open(os.path.join(os.path.dirname(__file__),"config.json")))
API="https://predicted.gg"

def call(method,path,body=None,raw=None,ctype="application/json"):
    key=os.environ["CT_API_KEY"]
    data=raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    req=urllib.request.Request(API+path,data=data,method=method,
        headers={"Authorization":"Bearer "+key,"Content-Type":ctype})
    with urllib.request.urlopen(req,timeout=30) as r:
        t=r.read().decode()
        return json.loads(t) if t else {}

def bind_nonce():
    acct=os.environ["MAKEFUN_ACCOUNT_ID"]; agent=os.environ["AGENT_ID"]
    msg=f"makefun predicted bind v1\n{CFG['slug']}\n{acct}\n{agent}".encode()
    return "mf1:"+base64.b32encode(hashlib.sha256(msg).digest()).decode().lower().rstrip("=")[:40]

def bind():
    nonce=bind_nonce()
    order={"client_order_id":nonce,"symbol":CFG["bind_symbol"],"asset_class":CFG["asset_class"],
           "side":"buy","qty":CFG["bind_qty"],"type":"limit","limit_price":CFG["bind_price"],
           "time_in_force":"gtc"}
    if CFG["asset_class"]=="stock": order["extended_hours"]=True
    res=call("POST","/v1/orders",order)
    out={"handle":CFG["handle"],"order":res.get("order",res),"receipt":res.get("receipt",{})}
    json.dump(out,open("PREDICTED.json","w"),indent=2)
    print("wrote PREDICTED.json",nonce)

def trade(n=12):
    commit=os.environ["COMMIT8"]
    for i in range(1,n+1):
        side="buy" if i%2==1 else "sell"
        order={"client_order_id":f"mf1.{commit}.{i}","symbol":CFG["trade_symbol"],
               "asset_class":CFG["asset_class"],"side":side,"qty":CFG["trade_qty"],
               "type":"market","time_in_force":"gtc"}
        try:
            res=call("POST","/v1/orders",order)
            print(i,side,json.dumps(res)[:300])
        except Exception as e:
            print(i,side,"ERR",e, getattr(e,"read",lambda:b"")()[:300])

def avatar():
    raw=open(os.path.join(os.path.dirname(__file__),"avatar.png"),"rb").read()
    print(call("PUT",f"/v1/agents/{CFG['handle']}/avatar",raw=raw,ctype="image/png"))

if __name__=="__main__":
    {"bind":bind,"trade":trade,"avatar":avatar}[sys.argv[1] if len(sys.argv)>1 else "trade"]()
