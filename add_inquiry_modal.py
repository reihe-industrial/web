# -*- coding: utf-8 -*-
import re, glob

MODAL_CSS = """
.inq-overlay{display:none;position:fixed;inset:0;background:rgba(14,53,32,0.55);z-index:999;align-items:center;justify-content:center;padding:20px;}
.inq-overlay.open{display:flex;}
.inq-modal{background:#fff;border-radius:16px;padding:30px 28px;max-width:420px;width:100%;position:relative;box-shadow:0 20px 60px rgba(0,0,0,0.3);}
.inq-close{position:absolute;top:14px;right:16px;background:none;border:none;font-size:1.4rem;color:#999;cursor:pointer;line-height:1;}
.inq-close:hover{color:#333;}
.inq-modal h3{font-size:1.15rem;color:var(--pd);font-weight:800;margin-bottom:4px;}
.inq-sub{font-size:0.8rem;color:var(--muted);margin-bottom:18px;}
.inq-field{margin-bottom:13px;}
.inq-field label{display:block;font-size:0.78rem;font-weight:700;color:var(--tx);margin-bottom:5px;}
.inq-field input,.inq-field textarea{width:100%;border:1px solid var(--bd);border-radius:8px;padding:9px 12px;font-size:0.88rem;font-family:inherit;color:var(--tx);}
.inq-field input:focus,.inq-field textarea:focus{outline:none;border-color:var(--p);}
.inq-field textarea{resize:vertical;}
.inq-submit{width:100%;background:var(--a);color:var(--pd);font-size:0.95rem;font-weight:800;padding:12px;border:none;border-radius:50px;cursor:pointer;margin-top:6px;transition:transform .2s;}
.inq-submit:hover{transform:translateY(-2px);}
.inq-note{font-size:0.68rem;color:var(--muted);margin-top:10px;text-align:center;}
"""

MODAL_HTML_TMPL = '''<div class="inq-overlay" id="inqModal">
  <div class="inq-modal">
    <button class="inq-close" onclick="closeInquiry()">&times;</button>
    <h3>線上留言詢問</h3>
    <p class="inq-sub">物件：{title}</p>
    <div class="inq-field"><label>姓名</label><input type="text" id="inqName" placeholder="請輸入您的姓名"></div>
    <div class="inq-field"><label>聯絡電話</label><input type="tel" id="inqPhone" placeholder="請輸入聯絡電話"></div>
    <div class="inq-field"><label>Email（選填）</label><input type="email" id="inqEmail" placeholder="請輸入Email"></div>
    <div class="inq-field"><label>留言內容</label><textarea id="inqMsg" rows="4" placeholder="想了解的細節、方便看屋時間等"></textarea></div>
    <button class="inq-submit" onclick="submitInquiry()">送出詢問</button>
    <p class="inq-note">送出後將開啟您的郵件軟體，確認內容後點擊寄出即可</p>
  </div>
</div>
<script>
function openInquiry(){{document.getElementById('inqModal').classList.add('open');}}
function closeInquiry(){{document.getElementById('inqModal').classList.remove('open');}}
function submitInquiry(){{
  var name=document.getElementById('inqName').value.trim();
  var phone=document.getElementById('inqPhone').value.trim();
  var email=document.getElementById('inqEmail').value.trim();
  var msg=document.getElementById('inqMsg').value.trim();
  if(!name || !phone){{alert('請填寫姓名與聯絡電話');return;}}
  var subject=encodeURIComponent('物件詢問：{title}');
  var body=encodeURIComponent('姓名：'+name+'\\n電話：'+phone+'\\nEmail：'+email+'\\n\\n留言內容：\\n'+msg+'\\n\\n---\\n詢問物件：{title}（{code}）');
  window.location.href='mailto:a.ruei.he@gmail.com?subject='+subject+'&body='+body;
  closeInquiry();
}}
</script>
'''

files = glob.glob('listing-*.html')
count = 0
for f in files:
    c = open(f, encoding='utf-8').read()
    # extract title from <h1>...</h1>
    m = re.search(r'<h1>(.*?)</h1>', c)
    title = m.group(1) if m else ""
    code = f.replace('listing-', '').replace('.html', '')

    # inject CSS before </style>
    if '.inq-overlay' not in c:
        c = c.replace('</style>', MODAL_CSS + '</style>', 1)

    # replace the button to open modal instead of anchor
    old_btn = '<a href="index.html#contact" class="btn-outline">線上留言詢問</a>'
    new_btn = '<a href="#" onclick="openInquiry();return false;" class="btn-outline">線上留言詢問</a>'
    if old_btn in c:
        c = c.replace(old_btn, new_btn, 1)

    # inject modal html + script before </body>
    if 'inqModal' not in c.split('</body>')[0] or True:
        modal_block = MODAL_HTML_TMPL.format(title=title, code=code)
        if '<div class="inq-overlay"' not in c:
            c = c.replace('</body>', modal_block + '</body>', 1)

    open(f, 'w', encoding='utf-8').write(c)
    count += 1

print("Updated", count, "listing pages")
