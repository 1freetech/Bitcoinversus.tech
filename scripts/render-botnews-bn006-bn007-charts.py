"""Professional nonhorizontal SmartCharts for BotNews BN.006/BN.007.
Both charts use dated, attributed first-party reported research values.
The catalog 120 review is documented in separate editorial QA notes.
"""
import hashlib,io,json,pathlib,urllib.request,time
from PIL import Image,ImageDraw,ImageFont
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/"qa/assets/botnews-bn006-bn007"; OUT.mkdir(parents=True,exist_ok=True)
MARK_URL="https://bitcoinversus.tech/wp-content/uploads/2026/11/bitcoinversus-neon-green-black-watermark.png"
MARK_SHA="2bcd079133f8132731679e12769a855759e117be268fb8e6153f7ee888827248"
r=urllib.request.Request(MARK_URL,headers={"User-Agent":"BitcoinVersus.tech SmartChart/1.0"})
with urllib.request.urlopen(r,timeout=25) as f:raw=f.read()
assert hashlib.sha256(raw).hexdigest()==MARK_SHA
MARK=Image.open(io.BytesIO(raw)).convert("RGB").resize((180,60),Image.Resampling.LANCZOS)
W,H=1320,825
BG=(8,12,11); GREEN=(57,255,20); ORANGE=(255,153,45); WHITE=(240,248,241); MUTED=(165,185,177); GRID=(55,71,65)
font="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
bold="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def f(s,b=False):return ImageFont.truetype(bold if b else font,s)
def base(title,subtitle):
    im=Image.new("RGB",(W,H),BG);d=ImageDraw.Draw(im)
    d.text((72,57),title,font=f(39,True),fill=WHITE)
    d.text((74,113),subtitle,font=f(22),fill=MUTED)
    d.line([(70,165),(1250,165)],fill=GRID,width=2)
    return im,d
def finalize(im,name):
    # Exactly one watermark application, sourced from immutable canonical mark.
    im.paste(MARK,(20,H-77))
    path=OUT/name
    im.save(path,"WEBP",quality=92,method=6)
    chk=Image.open(path)
    assert chk.format=="WEBP" and chk.size==(W,H)
    return {"file":str(path.relative_to(ROOT)),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"bytes":path.stat().st_size,"dimensions":[W,H],"canonical_watermark_pastes":1}
im,d=base("MODEL SPECIALIZER | FAILURE RATE","Google-reported simulated agent trials, 150 rollouts · lower is better")
left,right,top,bottom=270,1040,240,605
for val in [0,5,10,15,20]:
    y=bottom-(val/20)*(bottom-top)
    d.line([(left-50,y),(right+70,y)],fill=GRID,width=1)
    d.text((105,y-15),f"{val}%",font=f(21),fill=MUTED)
coords=[(left,bottom-14.7/20*(bottom-top)),(right,bottom-5.3/20*(bottom-top))]
d.line(coords,fill=GREEN,width=11)
for i,(x,y) in enumerate(coords):
    d.ellipse((x-20,y-20,x+20,y+20),fill=BG,outline=GREEN,width=8)
    d.text((x-57,y-75),["14.7%","5.3%"][i],font=f(35,True),fill=WHITE)
d.text((140,630),"BASELINE WORKFLOW",font=f(22,True),fill=MUTED)
d.text((865,630),"VERIFICATION-GATED",font=f(22,True),fill=GREEN)
d.text((420,690),"9.4 percentage points lower failure rate",font=f(22,True),fill=WHITE)
d.text((240,746),"Source: Google Research, Dec. 18, 2026 · Research prototype; not independent production evidence",font=f(17),fill=MUTED)
a=finalize(im,"bn006-model-specializer-slopegraph.webp")
im,d=base("WITNESS INTENT | DISGUISED PROMPTS","Vendor-reported F1 score on harmful requests disguised as poems/stories")
left,bottom,top=370,640,225
for val in [0,25,50,75,100]:
    y=bottom-(val/100)*(bottom-top)
    d.line([(195,y),(1110,y)],fill=GRID,width=1)
    d.text((118,y-13),str(val),font=f(21),fill=MUTED)
for val,x,color,lbl in [(91,450,GREEN,"WITNESS INTENT"),(55,850,ORANGE,"NEXT-BEST RIVAL")]:
    y=bottom-(val/100)*(bottom-top)
    d.rectangle((x-105,y,x+105,bottom),fill=color)
    d.text((x-35,y-55),str(val),font=f(38,True),fill=WHITE)
    w=d.textbbox((0,0),lbl,font=f(21,True))[2]
    d.text((x-w/2,662),lbl,font=f(21,True),fill=WHITE)
d.text((240,742),"Source: WitnessAI, Dec. 16, 2026 · 76 prompts; vendor-run test, not independently replicated",font=f(17),fill=MUTED)
b=finalize(im,"bn007-witness-intent-f1-vertical-bars.webp")
manifest_path=OUT/"charts-manifest.json"
manifest={"source":["https://www.research.google/blog/beyond-the-bottleneck-rapid-ai-prototyping-with-model-specializer/","https://witness.ai/blog/read-the-intent-not-the-words-inside-witness-intent/"],
          "catalog":"SmartChart 120, display #120 descending to #1; selection: BN.006 slopegraph #94, BN.007 Bar #92 (vertical orientation)",
          "horizontal_bar_charts":0,"charts":[a,b]}
manifest_path.write_text(json.dumps(manifest,indent=2)+"\n")
print(json.dumps(manifest,indent=2))
