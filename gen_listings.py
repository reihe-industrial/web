# -*- coding: utf-8 -*-
import json, os, re

# full raw spec data: code -> dict of extra fields not in listings.json
raw = {
"Z1959723": dict(age="33.3", floors="地上3層／1-3樓", layout="開放式", parking="無", face="西", zone2="乙種工業區", road="10", status="自用", agent="李武燦", section="順和段", addr="台中市西屯區工業區四十一路3號"),
"Z1959707": dict(age="19.7", floors="地上4層／1-4樓", layout="0房0廳0衛", parking="無", face="西北", zone2="特定農業區丁種建築用地", road="", status="自住", agent="歐穗鳳", section="珠格段", addr="南投縣埔里鎮下湳巷15號"),
"Z1959713": dict(age="30.7", floors="地上3層／地下1層／B1-3樓", layout="0房0廳0衛", parking="無", face="西北", zone2="工業區丁種建築用地", road="10", status="出租", agent="張現傑", section="鳳凰段", addr="台中市大里區工業九路33號"),
"Z1959714": dict(age="29.6", floors="地上3層／地下1層／B1-3樓", layout="0房0廳0衛", parking="無", face="西南", zone2="工業區丁種建築用地", road="10", status="出租", agent="張現傑", section="鳳凰段", addr="台中市大里區工業十四路12號"),
"Z1959710": dict(age="26.1", floors="地上4層／1-4樓", layout="0房0廳0衛", parking="無", face="東北", zone2="工業區丁種建築用地", road="15", status="自用", agent="劉佳穎", section="鳳凰段", addr="台中市大里區工業九路1號"),
"Z1959698": dict(age="28.5", floors="地上4層／地下1層／B1-4樓", layout="開放式", parking="無", face="東北", zone2="乙種工業區", road="7", status="自用", agent="歐穗鳳", section="上楓段", addr="台中市大雅區民生路三段267巷12號"),
"Z1959696": dict(age="39.3", floors="地上2層／1-2樓", layout="房廳衛", parking="無", face="東南", zone2="乙種工業區", road="15", status="出租", agent="陳仁奕", section="忠平段", addr="台中市太平區永平路二段346號"),
"Z1959716": dict(age="24.9", floors="地上4層／地下1層／B1-4樓", layout="開放式", parking="無", face="西南", zone2="工業區丁種建築用地", road="12", status="出租", agent="張現傑", section="光隆段", addr="台中市大里區工業十四路14號"),
"Z1959697": dict(age="26.6", floors="地上3層／地下1層／B1-3樓", layout="0房0廳0衛", parking="無", face="東", zone2="乙種工業區", road="5", status="空屋", agent="歐穗鳳", section="麻齊寮段", addr="苗栗縣公館鄉玉泉182號"),
"R306232": dict(age="", floors="", layout="0房0廳0衛", parking="", face="東", zone2="特定農業區丁種建築用地", road="25", status="空地", agent="", section="農試所段", addr="台中市霧峰區農試所段0486-0008、0486-0009地號"),
"Z1959690": dict(age="37.3", floors="地上3層／B1-3樓", layout="開放式", parking="無", face="", zone2="特定農業區丁種建築用地", road="12", status="自用", agent="歐穗鳳", section="苦苓腳段", addr="苗栗縣後龍鎮下浮尾119之6號"),
"Z1959689": dict(age="50", floors="地上2層／1-2樓", layout="開放式", parking="無", face="", zone2="特定農業區丁種建築用地", road="8", status="自用", agent="歐穗鳳", section="新南段", addr="南投縣名間鄉客庄巷28號"),
"R306230": dict(age="", floors="", layout="0房0廳0衛", parking="", face="", zone2="乙種工業區", road="15", status="自住", agent="", section="竹崙段", addr="彰化縣竹塘鄉竹崙段0470-0000 0471-0000 0472-0000地號"),
"Z1959755": dict(age="24.6", floors="地上2層／1-2樓", layout="0房0廳0衛", parking="無", face="", zone2="甲種工業區", road="4.5", status="自用", agent="歐穗鳳", section="蘆竹湳段流水潭", addr="苗栗縣頭份市工業路111號"),
"Z1959756": dict(age="4.8", floors="地上3層／1樓", layout="0房0廳0衛", parking="私有", face="", zone2="乙種工業區", road="7", status="其他", agent="陳仁奕", section="茄投段", addr="台中市龍井區茄投路一段85巷23號"),
"R306223": dict(age="", floors="", layout="0房0廳0衛", parking="", face="", zone2="工業區丁種建築用地", road="20", status="空地", agent="歐穗鳳", section="中興段", addr="苗栗縣銅鑼鄉中興段0154-0000地號"),
"Z1959666": dict(age="1.6", floors="地上1層／1樓", layout="0房0廳0衛", parking="門前停車", face="", zone2="乙種工業區", road="6", status="空屋", agent="陳仁奕", section="永安段", addr="台中市梧棲區向上路九段321巷18號"),
"P185830": dict(age="", floors="", layout="0房0廳0衛", parking="", face="", zone2="特定農業區丁種建築用地", road="", status="自住", agent="", section="和群段", addr="彰化縣和美鎮和群段地號１１１０、１１０８-４、１１０９"),
"A1428903": dict(age="5.9", floors="地上2層／1-2樓", layout="開放式", parking="無", face="東南", zone2="關連工業區", road="6", status="自用", agent="張現傑", section="永安段", addr="台中市梧棲區向上路九段321巷26號"),
"P185825": dict(age="", floors="", layout="0房0廳0衛", parking="", face="西北", zone2="乙種工業區", road="9", status="空地", agent="", section="錦州段", addr="台中市霧峰區錦州段1139-0033等地號"),
"R306222": dict(age="", floors="", layout="房廳衛", parking="", face="", zone2="乙種工業區", road="10", status="空地", agent="羅長庚", section="永興段", addr="南投縣南投市永興段536,539,540,541-1,542-1,543地號"),
"P185761": dict(age="", floors="", layout="0房0廳0衛", parking="無", face="", zone2="工業區丁種建築用地", road="35", status="出租", agent="羅長庚", section="上林段", addr="彰化縣鹿港鎮上林段0130-0002地號"),
"Z1959705": dict(age="38.7", floors="地上2層／地下1層／B1-2樓", layout="開放式", parking="無", face="東", zone2="乙種工業區", road="12", status="其他", agent="", section="協和段", addr="台中市西屯區工業區八路14號"),
"Z1959700": dict(age="33.1", floors="地上5層／1-5樓", layout="0房0廳0衛", parking="庭院車位", face="西", zone2="乙種工業區", road="18", status="自住", agent="", section="順和段", addr="台中市西屯區工業區四十二路5號"),
}

agent_map = {
    "李武燦": ("person-li.html","assets/persons/li/photo.jpg","專案業務經理"),
    "歐穗鳳": ("person-ou.html","assets/persons/ou/photo.jpg","專案業務經理"),
    "陳仁奕": ("person-chen.html","assets/persons/chen/photo.jpg","專案業務經理"),
    "張現傑": ("person-zhang.html","assets/persons/zhang/photo.jpg","業務總監"),
    "劉佳穎": ("person-liu.html","assets/persons/liu/photo.jpg","專案業務經理"),
    "羅長庚": ("person-luo.html","assets/persons/luo/photo.jpg","專案業務經理"),
}

photo_counts = {
"Z1959723":6,"Z1959707":1,"Z1959713":5,"Z1959714":6,"Z1959710":1,"Z1959698":8,"Z1959696":6,
"Z1959716":7,"Z1959697":6,"R306232":9,"Z1959690":6,"Z1959689":5,"R306230":6,"Z1959755":4,
"Z1959756":4,"R306223":5,"Z1959666":5,"P185830":5,"A1428903":7,"P185825":1,"R306222":4,
"P185761":5,"Z1959705":7,"Z1959700":11,
}

listings = json.load(open("assets/data/listings.json", encoding="utf-8"))
by_code = {d["code"]: d for d in listings}

# own_page map (from earlier build): which listings are 園區物件 (yellow) vs 鄰近物件, and their home park page
own_page = {
    "Z1959723":"park-taichung","Z1959705":"park-taichung",
    "Z1959713":"park-dali","Z1959714":"park-dali","Z1959710":"park-dali","Z1959716":"park-dali",
    "Z1959755":"park-toufen","R306222":"park-zhangbin",
    "Z1959707":"park-nangang","Z1959689":"park-nangang",
}

def spec_row(label, value):
    if not value:
        return ""
    return f'<div class="sp"><div class="sl">{label}</div><div class="sv">{value}</div></div>'

def gallery_html(code, n):
    imgs = [f"assets/listings/{code}/{i:02d}.jpg" for i in range(1, n+1)]
    if n == 1:
        return f'<div class="gallery" style="grid-template-columns:1fr;height:380px;"><div class="main"><img src="{imgs[0]}" alt=""></div></div>'
    main = imgs[0]
    side1 = imgs[1] if n > 1 else imgs[0]
    side2 = imgs[2] if n > 2 else imgs[0]
    more_html = ""
    if n > 3:
        more_html = f'<div class="more">+{n-2} 張照片</div>'
    return f'''<div class="gallery">
    <div class="main"><img src="{main}" alt=""></div>
    <div class="side">
      <div><img src="{side1}" alt=""></div>
      <div><img src="{side2}" alt="">{more_html}</div>
    </div>
  </div>'''

TEMPLATE = '''<!DOCTYPE html>
<html lang="zh-TW">
<head>
<meta charset="UTF-8"/>
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="assets/common/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="assets/common/favicon-192.png">
<link rel="apple-touch-icon" href="assets/common/apple-touch-icon.png">
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>{title}｜瑞禾開發</title>
<meta name="description" content="{addr}，總價{price:,}萬，{spec_desc}">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
*,*::before,*::after{{box-sizing:border-box;margin:0;padding:0;}}
html{{scroll-behavior:smooth;}}
body{{font-family:'Noto Sans TC','Microsoft JhengHei',sans-serif;background:#fff;color:#1a2635;line-height:1.75;}}
:root{{
  --p:#1C5739;--pd:#0e3520;--a:#EAB500;--ad:#c99a00;
  --gm:#2a7a52;--gl:#AFC89D;--bg:#f5f8f6;--bd:#deeae2;
  --tx:#1a2635;--muted:#5a6a6a;--r:12px;
  --sh:0 2px 12px rgba(28,87,57,0.08);--shh:0 10px 32px rgba(28,87,57,0.16);
}}
nav{{position:sticky;top:0;z-index:200;background:#fff;height:64px;padding:0 5%;display:flex;align-items:center;justify-content:space-between;box-shadow:0 1px 0 var(--bd),0 2px 12px rgba(0,0,0,0.06);}}
.nav-logo{{height:38px;width:auto;display:block;}}
.nav-back{{color:var(--muted);text-decoration:none;font-size:0.85rem;font-weight:500;padding:7px 14px;border-radius:8px;border:1px solid var(--bd);transition:all .18s;}}
.nav-back:hover{{color:var(--p);background:var(--bg);}}
.breadcrumb{{padding:14px 5% 0;font-size:0.76rem;color:var(--muted);display:flex;gap:6px;flex-wrap:wrap;}}
.breadcrumb a{{color:var(--muted);text-decoration:none;}}
.breadcrumb a:hover{{color:var(--p);}}
.breadcrumb .sep{{color:#bbb;}}
.wrap{{max-width:1100px;margin:0 auto;padding:18px 5% 50px;}}
.tags-row{{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px;}}
.tag-park{{background:var(--a);color:var(--pd);font-size:0.7rem;font-weight:800;padding:3px 12px;border-radius:20px;}}
.tag-nearby{{background:#4caf50;color:#fff;font-size:0.7rem;font-weight:800;padding:3px 12px;border-radius:20px;}}
.tag-status{{background:#d84315;color:#fff;font-size:0.7rem;font-weight:800;padding:3px 12px;border-radius:20px;}}
h1{{font-size:clamp(1.4rem,3vw,2rem);color:var(--pd);font-weight:800;margin-bottom:6px;}}
.loc{{font-size:0.92rem;color:var(--muted);margin-bottom:20px;}}
.gallery{{display:grid;grid-template-columns:2fr 1fr;gap:8px;border-radius:14px;overflow:hidden;margin-bottom:28px;height:420px;}}
.gallery .main{{grid-row:1/3;}}
.gallery img{{width:100%;height:100%;object-fit:cover;display:block;}}
.gallery .side{{display:grid;grid-template-rows:1fr 1fr;gap:8px;height:100%;}}
.gallery .side > div{{position:relative;overflow:hidden;}}
.gallery .more{{position:absolute;inset:0;background:rgba(14,53,32,0.6);color:#fff;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:1.1rem;}}
.layout{{display:grid;grid-template-columns:1.6fr 1fr;gap:24px;align-items:start;}}
.card{{background:#fff;border:1px solid var(--bd);border-radius:var(--r);padding:22px 24px;margin-bottom:18px;}}
.card h3{{font-size:0.95rem;color:var(--p);font-weight:800;margin-bottom:14px;display:flex;align-items:center;gap:7px;}}
.card h3 .ic{{width:24px;height:24px;background:var(--gl);border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:0.78rem;flex-shrink:0;}}
.spec-grid{{display:grid;grid-template-columns:1fr 1fr;gap:0;}}
.spec-grid .sp{{padding:10px 6px;border-bottom:1px solid #edf3ee;}}
.spec-grid .sl{{font-size:0.72rem;color:var(--muted);}}
.spec-grid .sv{{font-size:0.92rem;color:var(--tx);font-weight:700;margin-top:2px;}}
.price-box{{background:var(--pd);border-radius:var(--r);padding:22px 24px;color:#fff;text-align:center;position:sticky;top:80px;}}
.price-box .lbl{{font-size:0.74rem;color:rgba(255,255,255,0.6);}}
.price-box .amt{{font-size:2rem;font-weight:900;color:var(--a);margin:6px 0 4px;}}
.price-box .unit{{font-size:0.78rem;color:rgba(255,255,255,0.7);margin-bottom:14px;}}
.btn-gold{{display:block;background:var(--a);color:var(--pd);font-size:0.95rem;font-weight:800;padding:12px;border-radius:50px;text-decoration:none;margin-bottom:10px;transition:transform .2s;}}
.btn-gold:hover{{transform:translateY(-2px);}}
.btn-outline{{display:block;background:transparent;color:#fff;border:1.5px solid rgba(255,255,255,0.4);font-size:0.9rem;font-weight:700;padding:11px;border-radius:50px;text-decoration:none;transition:all .2s;}}
.btn-outline:hover{{background:rgba(255,255,255,0.1);}}
.agent-mini{{display:flex;align-items:center;gap:10px;background:rgba(255,255,255,0.08);border-radius:10px;padding:10px 12px;margin-top:16px;text-align:left;}}
.agent-mini img{{width:40px;height:40px;border-radius:50%;object-fit:cover;flex-shrink:0;}}
.agent-mini .n{{font-size:0.85rem;font-weight:700;}}
.agent-mini .r{{font-size:0.68rem;color:rgba(255,255,255,0.6);}}
.agent-mini a{{color:inherit;text-decoration:none;display:flex;align-items:center;gap:10px;}}
.related{{margin-top:10px;}}
.rel-link{{display:inline-flex;align-items:center;gap:6px;background:var(--bg);border:1px solid var(--bd);color:var(--p);font-size:0.82rem;font-weight:700;padding:9px 16px;border-radius:50px;text-decoration:none;}}
.rel-link:hover{{background:var(--p);color:#fff;}}
footer{{background:#0a2516;color:rgba(255,255,255,0.42);text-align:center;padding:20px 5%;font-size:0.77rem;line-height:1.8;}}
footer a{{color:var(--gl);text-decoration:none;}}footer a:hover{{color:var(--a);}}
@media(max-width:760px){{.layout{{grid-template-columns:1fr;}}.gallery{{grid-template-columns:1fr;height:auto;}}.gallery .main{{height:260px;}}.gallery .side{{display:none;}}.price-box{{position:static;}}}}
</style>
</head>
<body>

<nav id="top">
  <a href="index.html"><img src="assets/common/logo.png" alt="瑞禾不動產經紀股份有限公司" class="nav-logo"></a>
  <a href="search.html" class="nav-back">← 返回物件搜尋</a>
</nav>

<div class="breadcrumb">
  <a href="index.html">首頁</a><span class="sep">›</span>
  <a href="search.html">物件搜尋</a><span class="sep">›</span>
  <a href="{park_page}.html">{park_name}</a><span class="sep">›</span>
  <span>{title}</span>
</div>

<div class="wrap">
  <div class="tags-row">
    <span class="{tag_class}">{tag_text}・{park_name}</span>
    <span class="tag-status">出售中</span>
  </div>
  <h1>{title}</h1>
  <div class="loc">📍 {addr}{section_disp}</div>

  {gallery}

  <div class="layout">
    <div>
      <div class="card">
        <h3><span class="ic">📐</span>物件規格</h3>
        <div class="spec-grid">
          <div class="sp"><div class="sl">總價</div><div class="sv">NT$ {price:,} 萬</div></div>
          <div class="sp"><div class="sl">單價</div><div class="sv">{unit_price} 萬／坪</div></div>
          <div class="sp"><div class="sl">{build_label}</div><div class="sv">{build}</div></div>
          <div class="sp"><div class="sl">地坪</div><div class="sv">{land}</div></div>
          {age_row}
          {floors_row}
          {layout_row}
          {face_row}
          <div class="sp"><div class="sl">使用分區</div><div class="sv">{zone}</div></div>
          {road_row}
          {parking_row}
          {status_row}
          <div class="sp"><div class="sl">物件類型</div><div class="sv">{ptype}</div></div>
          <div class="sp"><div class="sl">交易種類</div><div class="sv">買賣</div></div>
        </div>
      </div>
      <div class="card">
        <h3><span class="ic">📝</span>物件說明</h3>
        <p style="font-size:0.88rem;color:var(--tx);line-height:1.9;">{desc}</p>
      </div>
    </div>

    <div>
      <div class="price-box">
        <div class="lbl">總價</div>
        <div class="amt">NT$ {price:,} 萬</div>
        <div class="unit">單價 {unit_price} 萬／坪</div>
        <a href="tel:0800329029" class="btn-gold">立即致電洽詢</a>
        <a href="index.html#contact" class="btn-outline">線上留言詢問</a>
        {agent_card}
      </div>
    </div>
  </div>

  <div class="related">
    <a href="{park_page}.html" class="rel-link">查看{park_name}其他物件 →</a>
  </div>
</div>

<footer>
  <p>© 2025 瑞禾不動產經紀股份有限公司（RUIHE Real Estate）・中臺灣工業不動產專業服務</p>
  <p>臺中市南屯區益豐路四段91號 ｜ Tel: 0800-329029</p>
</footer>

</body>
</html>
'''

generated = []
for code, base in by_code.items():
    r = raw[code]
    n = photo_counts[code]
    is_own = code in own_page
    park_page = own_page.get(code, base["link"].split("#")[0].replace(".html",""))
    tag_class = "tag-park" if is_own else "tag-nearby"
    tag_text = "園區物件" if is_own else "鄰近物件"

    build_label = "建坪（登記坪數）" if base["bucket"] != "土地" else "登記坪數"
    section_disp = f"（{r['section']}）" if r.get("section") else ""

    age_row = spec_row("屋齡", f"約 {r['age']} 年") if r.get("age") else ""
    floors_row = spec_row("樓層", r["floors"]) if r.get("floors") else ""
    layout_row = spec_row("格局", r["layout"]) if r.get("layout") else ""
    face_row = spec_row("朝向", r["face"]) if r.get("face") else ""
    road_row = spec_row("面臨路寬", f"{r['road']} 米") if r.get("road") else ""
    parking_row = spec_row("車位", r["parking"]) if r.get("parking") else ""
    status_row = spec_row("使用狀態", r["status"]) if r.get("status") else ""

    agent_card = ""
    if r.get("agent") and r["agent"] in agent_map:
        page, photo, role = agent_map[r["agent"]]
        agent_card = f'''<a href="{page}" class="agent-mini">
          <img src="{photo}" alt="{r['agent']}">
          <div><div class="n">{r['agent']}</div><div class="r">{role}・負責承辦</div></div>
        </a>'''

    if base["bucket"] == "土地":
        desc = f"{base['county']}{base['district']}精華地段產業用地，使用分區為{r['zone2']}，交通便利、產權清楚，適合企業設廠或土地開發投資，歡迎洽詢了解詳情。"
    else:
        desc = f"位於{base['county']}{base['district']}，鄰近工業區主要幹道，交通便利、進出貨動線良好。廠房產權清楚、合法登記，歡迎預約實地看屋。"

    spec_desc = f"{'登記坪數' if base['bucket']!='土地' else '土地坪數'}{base['build'] if base['bucket']!='土地' else base['land']}，{r['zone2']}。"

    html = TEMPLATE.format(
        title=base["title"], addr=r["addr"], price=base["price"], spec_desc=spec_desc,
        park_page=park_page, park_name=base["park_name"], tag_class=tag_class, tag_text=tag_text,
        section_disp=section_disp, gallery=gallery_html(code, n),
        unit_price=f"{base['price']/float(base['land'].replace(' 坪','').replace(',','')):.2f}" if base['bucket']!='土地' and base['build']!='—' else f"{base['price']/float(base['land'].replace(' 坪','').replace(',','')):.2f}",
        build_label=build_label, build=base["build"], land=base["land"],
        age_row=age_row, floors_row=floors_row, layout_row=layout_row, face_row=face_row,
        zone=base["zone"], road_row=road_row, parking_row=parking_row, status_row=status_row,
        ptype=base["ptype"], desc=desc, agent_card=agent_card
    )
    fname = f"listing-{code}.html"
    open(fname, "w", encoding="utf-8").write(html)
    generated.append(fname)

print("Generated", len(generated), "files")
