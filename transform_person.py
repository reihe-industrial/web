# -*- coding: utf-8 -*-
import re

people = {
"person-zhang.html": dict(tag="業務總監・瑞禾不動產", name="張現傑", role="瑞禾不動產 業務總監",
    tagline="長庚大學資訊管理研究所畢業，持有不動產經紀人證照，具備深厚的商用不動產業務執行與市場分析能力。",
    badges=[("學","長庚大學<br>資訊管理研究所"),("證","不動產經紀人<br>證照"),("職","曾任信義全球資產<br>中區商仲部總監"),("績","主導成立信義<br>中區商仲部")],
    phone="0953909777", photo="zhang"),
"person-ou.html": dict(tag="業務經理・瑞禾不動產", name="歐穗鳳", role="瑞禾不動產 業務經理",
    tagline="高雄餐旅大學旅館管理系畢業，擁有不動產營業員證書，累積豐富的不動產買賣與租賃協調實務經驗。",
    badges=[("學","高雄餐旅大學<br>旅館管理系"),("證","不動產營業員<br>證書"),("歷","台灣房屋3年<br>代書事務所2年"),("專","買賣租賃<br>協調服務")],
    phone="0972082517", photo="ou"),
"person-chen.html": dict(tag="業務經理・瑞禾不動產", name="陳仁奕", role="瑞禾不動產 業務經理",
    tagline="建國科技大學土木工程系畢業，自115年起投入經濟部工業局工業區媒合專案，是團隊中資深的工業地產專業經理人。",
    badges=[("學","建國科技大學<br>土木工程系"),("證","不動產營業員<br>證書"),("案","經濟部工業區<br>媒合專案"),("區","全興・線西・<br>大甲・銅鑼")],
    phone="0986829319", photo="chen"),
"person-li.html": dict(tag="業務經理・店長・瑞禾不動產", name="李武燦", role="瑞禾不動產 業務經理・店長",
    tagline="現任瑞禾不動產店長，持有不動產營業員證書及租賃住宅管理人員證照，深耕工業不動產領域多年。",
    badges=[("職","瑞禾不動產<br>店長"),("證","營業員＋租賃<br>管理人員證照"),("區","台中市・<br>彰化縣工業園區"),("專","買賣租賃<br>仲介服務")],
    phone="0936497985", photo="li"),
"person-liu.html": dict(tag="業務經理・瑞禾不動產", name="劉佳穎", role="瑞禾不動產 業務經理",
    tagline="長期深耕中臺灣工業不動產市場，對苗栗縣、台中市、南投縣的工業園區市場動態相當熟悉。",
    badges=[("區","南崗・<br>大甲幼獅"),("區","頭份・<br>竹南"),("區","潭子・<br>竹山"),("專","廠房廠地<br>買賣租賃")],
    phone="0958759313", photo="liu"),
"person-luo.html": dict(tag="業務經理・店長・瑞禾不動產", name="羅長庚", role="瑞禾不動產 業務經理・店長",
    tagline="國立勤益科技大學機電產研所畢業，持有不動產營業員證書及農地規劃師證照，現任瑞禾不動產店長。",
    badges=[("學","勤益科大機電<br>產研管理碩專班"),("證","農地規劃師<br>證照"),("職","瑞禾不動產<br>店長"),("專","市地重劃區<br>開發媒合")],
    phone="0913696901", photo="luo"),
"person-wang.html": dict(tag="業務經理・店長・瑞禾不動產", name="王廷家", role="瑞禾不動產 業務經理・店長",
    tagline="南開科技大學行銷流通管理系畢業，持有不動產經紀人證照，長期深耕台中市新興重劃區。",
    badges=[("學","南開科大<br>行銷流通系"),("證","不動產經紀人<br>證照"),("職","瑞禾不動產<br>店長"),("績","單元二・三・<br>十三期重劃整合")],
    phone="0906566158", photo="wang"),
"person-zeng.html": dict(tag="業務經理・瑞禾不動產", name="曾甄茹", role="瑞禾不動產 業務經理",
    tagline="長期深耕中臺灣工業不動產市場，熟悉工業區法規與設廠流程，以專業市場分析協助客戶找到最適合的方案。",
    badges=[("區","彰濱・<br>台中"),("區","大甲幼獅・<br>芳苑・竹山"),("專","廠房廠地<br>買賣租賃"),("熟","工業區法規<br>設廠流程")],
    phone="0935591335", photo="zeng"),
"person-zhang-kx.html": dict(tag="協理・瑞禾不動產", name="張凱翔", role="瑞禾不動產 協理",
    tagline="逢甲大學都市計畫與空間資訊學系研究所畢業，熟悉市地重劃、自辦產業園區開發輔導，是公司重要的行政策略核心。",
    badges=[("學","逢甲大學都市<br>計畫空間資訊所"),("專","市地重劃<br>輔導"),("專","產業園區<br>開發"),("職","行政策略<br>核心")],
    phone="0966118068", photo="zhang-kx"),
"person-zhang-wc.html": dict(tag="秘書・瑞禾不動產", name="張維純", role="瑞禾不動產 秘書",
    tagline="朝陽科技大學傳播藝術系畢業，持有不動產經紀人證照，兼具傳播美學與不動產實務的複合專業。",
    badges=[("學","朝陽科大<br>傳播藝術系"),("證","不動產經紀人<br>證照"),("專","行政事務<br>管理"),("專","物件行銷<br>上架")],
    phone="0987155020", photo="zhang-wc"),
"person-huang-jz.html": dict(tag="行政人員・瑞禾不動產", name="黃家禎", role="瑞禾不動產 行政人員",
    tagline="朝陽科技大學會計系畢業，擁有不動產營業員證書，具備紮實的財務會計與行政管理背景。",
    badges=[("學","朝陽科大<br>會計系"),("證","不動產營業員<br>證書"),("專","文書帳務<br>處理"),("專","財務報表<br>製作")],
    phone="0923234663", photo="huang-jz"),
"person-chen-yh.html": dict(tag="執行地政士・勝浤地政士事務所", name="陳元宏", role="瑞禾不動產 執行地政士",
    tagline="逢甲大學建設學院碩士班畢業，現任職於勝浤地政士事務所，在地政士領域深耕超過15年。",
    badges=[("學","逢甲大學<br>建設學院碩士"),("職","勝浤地政士<br>事務所"),("歷","逾15年<br>地政士資歷"),("專","產業用地<br>法規")],
    phone="0423803560", photo="chen-yh"),
"person-luo-qw.html": dict(tag="執行副總・瑞禾不動產", name="羅清萬", role="瑞禾不動產 執行副總",
    tagline="逢甲大學建設學院碩士班畢業，持有不動產經紀人證照，累積逾10年不動產仲介實務經驗。",
    badges=[("學","逢甲大學<br>建設學院碩士"),("證","不動產經紀人<br>證照"),("歷","逾10年<br>仲介實務"),("專","市地重劃<br>輔導")],
    phone="0909333196", photo="luo-qw"),
}

HERO2_CSS = """
/* ── HERO v2 (badge style) ── */
.hero2{background:linear-gradient(100deg,#f7f4ea 0%,#eef3ea 55%,#e7f0e6 100%);padding:0;position:relative;overflow:hidden;}
.hero2-grid{display:grid;grid-template-columns:1.15fr 0.85fr;gap:0;align-items:stretch;min-height:480px;}
.hero2-text{padding:44px 4% 44px 5%;display:flex;flex-direction:column;justify-content:center;position:relative;z-index:2;}
.hero2-lbl{display:inline-flex;align-items:center;gap:8px;font-size:0.7rem;font-weight:700;color:var(--p);letter-spacing:.2em;margin-bottom:14px;}
.hero2-lbl::before{content:'';width:24px;height:2px;background:var(--a);}
.hero2-name{font-size:clamp(2rem,4.2vw,2.9rem);font-weight:900;color:var(--pd);line-height:1.15;}
.hero2-role{font-size:1.05rem;color:var(--p);font-weight:700;margin-top:6px;}
.hero2-tagline{font-size:0.88rem;color:var(--muted);margin-top:14px;max-width:440px;line-height:1.85;}
.hero2-badges{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:24px;max-width:440px;}
.hbadge{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--bd);border-radius:10px;padding:10px 13px;}
.hbadge .num{width:30px;height:30px;border-radius:50%;background:var(--pd);color:var(--a);font-size:0.78rem;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0;}
.hbadge .tx{font-size:0.74rem;color:var(--tx);font-weight:600;line-height:1.4;}
.hero2-cta{display:flex;gap:10px;margin-top:26px;flex-wrap:wrap;}
.hero2-photo{position:relative;overflow:hidden;}
.hero2-photo img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block;min-height:380px;}
.hero2-photo::before{content:'';position:absolute;inset:0;background:linear-gradient(100deg,#eef3ea 0%,rgba(238,243,234,0) 14%);z-index:1;}
.hero2-ring{position:absolute;border-radius:50%;border:36px solid rgba(28,87,57,0.05);pointer-events:none;}
.hero2-ring.r1{width:260px;height:260px;top:-60px;right:8%;}
.hero2-ring.r2{width:160px;height:160px;bottom:-50px;left:10%;}
@media(max-width:760px){.hero2-grid{grid-template-columns:1fr;}.hero2-photo img{min-height:280px;}.hero2-badges{grid-template-columns:1fr 1fr;}}

/* ── FOOTER ── */"""

for fname, d in people.items():
    c = open(fname, encoding='utf-8').read()

    # 1. inject CSS
    c = c.replace("/* ── FOOTER ── */", HERO2_CSS, 1)

    # 2. replace hero section: match from <section class="hero"> to its matching </section>
    hero_pattern = re.compile(r'<section class="hero">.*?\n</section>', re.S)
    badges_html = "".join(
        f'<div class="hbadge"><div class="num">{num}</div><div class="tx">{txt}</div></div>'
        for num, txt in d["badges"]
    )
    new_hero = f'''<section class="hero2">
  <div class="hero2-ring r1"></div>
  <div class="hero2-ring r2"></div>
  <div class="hero2-grid">
    <div class="hero2-text">
      <div class="hero2-lbl">TEAM MEMBER・{d["tag"].split("・")[0]}</div>
      <div class="hero2-name">{d["name"]}</div>
      <div class="hero2-role">{d["role"]}</div>
      <p class="hero2-tagline">{d["tagline"]}</p>
      <div class="hero2-badges">{badges_html}</div>
      <div class="hero2-cta">
        <a href="tel:{d["phone"]}" class="btn-call">立即致電 {d["phone"][:4]}-{d["phone"][4:7]}-{d["phone"][7:]}</a>
        <a href="#" class="btn-line">LINE 加好友</a>
      </div>
    </div>
    <div class="hero2-photo">
      <img src="assets/persons/{d["photo"]}/photo.jpg" alt="{d["name"]}">
    </div>
  </div>
</section>'''
    new_c, n = hero_pattern.subn(new_hero, c, count=1)
    if n != 1:
        print("FAILED hero swap:", fname)
        continue
    open(fname, 'w', encoding='utf-8').write(new_c)
    print("Updated", fname)
