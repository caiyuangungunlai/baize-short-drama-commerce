#!/usr/bin/env python3
"""BAIZE Short Drama Commerce - original tool. No scraping, no copied scripts."""
import argparse,csv,html,io,json,os,re
from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import urlparse,parse_qs
BANNED=["最便宜","第一","根治","100%有效","保证赚钱","稳赚","包爆","全网最低","治愈","药到病除"]
TEMPLATES=[
 ("婆媳日常","冲突:误会与体谅","钩子:妈,这事您真误会我了","反转:用行动化解","商品自然出现于日常场景"),
 ("国货情怀","冲突:老手艺被质疑","钩子:这东西我用了二十年","反转:品质经得住看","展示原料/工艺/实测,不夸大"),
 ("家长里短","冲突:省钱与品质","钩子:便宜没好货?先看完","反转:算清每用一次成本","价格锚点真实可查"),
 ("邻里互助","冲突:难题没人帮","钩子:这点小事难住一家人","反转:工具解决具体问题","前后对比真实拍摄"),
]
def score(p):
 s=0; reasons=[]
 price=float(p.get("price",0)); comm=float(p.get("commission_rate",0)); days=int(p.get("trend_days",99)); rivals=int(p.get("rival_hits",99)); likes=int(p.get("likes",0))
 if 9.9<=price<=39: s+=25;reasons.append("客单9.9-39易决策")
 elif price<=69: s+=12;reasons.append("客单偏高需强信任")
 else: reasons.append("客单过高新手慎入")
 if comm>=0.2: s+=20;reasons.append("佣金>=20%")
 elif comm>=0.1: s+=10
 if days<=3: s+=20;reasons.append("近3天起势")
 elif days<=7: s+=10
 else: reasons.append("趋势已久")
 if rivals<=2: s+=20;reasons.append("爆款竞品少")
 elif rivals<=5: s+=8
 else: reasons.append("竞品已多")
 if likes>=1000: s+=15;reasons.append("千赞验证")
 elif likes>=100: s+=8
 verdict="可小测" if s>=65 else "观察" if s>=45 else "不建议"
 return {"score":s,"verdict":verdict,"reasons":reasons}
def compliance(text):
 hits=[w for w in BANNED if w in text]
 return {"ok":not hits,"hits":hits,"note":"广告标识、功效实证、价格真实、AI生成标识按平台规则"}
def script(product,template=0):
 t=TEMPLATES[template%len(TEMPLATES)]
 return f"""# 原创短剧带货脚本骨架（{t[0]}）
产品:{product} | 时长:90-150秒 | 前3秒钩子:{t[2]}
0-15s {t[1]};15-60s 冲突升级,人物关系说清;60-105s {t[3]};105-135s {t[4]},展示使用过程;结尾:真实价格/规格/购买路径,标广告。
台词口语化一句<=15字;字幕独立看懂;不搬运他人视频/台词/音乐,AI生成按平台标识。"""
def roi(gmv,rate,cost): return {"gmv":gmv,"commission":round(gmv*rate,2),"cost":cost,"net":round(gmv*rate-cost,2),"note":"假设测算非收入承诺,扣退货/投流/税费"}
def demo():
 p={"name":"示例国货日用品","price":19.9,"commission_rate":0.25,"trend_days":2,"rival_hits":2,"likes":1200}
 print(json.dumps({"product":p,"score":score(p),"script":script(p["name"]),"compliance":compliance("真实展示"),"roi_example":roi(10000,0.25,300)},ensure_ascii=False,indent=2))
class H(BaseHTTPRequestHandler):
 def do_GET(self):
  q=parse_qs(urlparse(self.path).query); name=html.escape(q.get("product",["示例产品"])[0])
  body=f"<h1>BAIZE 短剧带货工具</h1><p>借AI之翼，立财富之基，守修行之魂</p><form><input name=product value='{name}'><button>生成脚本</button></form><pre>{html.escape(script(name))}</pre><p>选品:9.9-39元、近3天起势、竞品少、佣金合理。合规:不搬运、不夸大、标广告/AI。</p>".encode()
  self.send_response(200);self.send_header("Content-Type","text/html;charset=utf-8");self.end_headers();self.wfile.write(body)
 def log_message(self,*a): pass
if __name__=="__main__":
 ap=argparse.ArgumentParser();ap.add_argument("cmd",nargs="?",default="demo");ap.add_argument("--product",default="示例产品");ap.add_argument("--price",type=float,default=19.9);a=ap.parse_args()
 if a.cmd=="serve": HTTPServer(("127.0.0.1",8770),H).serve_forever()
 elif a.cmd=="script": print(script(a.product))
 elif a.cmd=="score": print(json.dumps(score({"price":a.price,"commission_rate":.25,"trend_days":2,"rival_hits":2,"likes":1200}),ensure_ascii=False))
 else: demo()
