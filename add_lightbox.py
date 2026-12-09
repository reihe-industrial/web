# -*- coding: utf-8 -*-
import re, glob, os

LIGHTBOX_CSS = """
.lb-overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,0.92);z-index:1000;align-items:center;justify-content:center;}
.lb-overlay.open{display:flex;}
.lb-overlay img{max-width:90vw;max-height:85vh;object-fit:contain;display:block;}
.lb-close{position:absolute;top:18px;right:24px;background:none;border:none;color:#fff;font-size:2rem;cursor:pointer;line-height:1;z-index:2;}
.lb-nav{position:absolute;top:50%;transform:translateY(-50%);background:rgba(255,255,255,0.12);border:none;color:#fff;font-size:1.8rem;width:48px;height:48px;border-radius:50%;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:background .2s;}
.lb-nav:hover{background:rgba(255,255,255,0.25);}
.lb-prev{left:18px;}
.lb-next{right:18px;}
.lb-count{position:absolute;bottom:20px;left:50%;transform:translateX(-50%);color:#fff;font-size:0.85rem;background:rgba(0,0,0,0.4);padding:4px 14px;border-radius:20px;}
.gallery img{cursor:pointer;}
"""

LIGHTBOX_HTML_TMPL = '''<div class="lb-overlay" id="lbOverlay" onclick="if(event.target===this)closeLightbox()">
  <button class="lb-close" onclick="closeLightbox()">&times;</button>
  <button class="lb-nav lb-prev" onclick="lbNav(-1)">&#8249;</button>
  <img id="lbImg" src="" alt="">
  <button class="lb-nav lb-next" onclick="lbNav(1)">&#8250;</button>
  <div class="lb-count" id="lbCount"></div>
</div>
<script>
var lbPhotos = {photos};
var lbIndex = 0;
function openLightbox(i){{
  lbIndex = i;
  document.getElementById('lbImg').src = lbPhotos[lbIndex];
  document.getElementById('lbCount').textContent = (lbIndex+1) + ' / ' + lbPhotos.length;
  document.getElementById('lbOverlay').classList.add('open');
}}
function closeLightbox(){{document.getElementById('lbOverlay').classList.remove('open');}}
function lbNav(d){{
  lbIndex = (lbIndex + d + lbPhotos.length) % lbPhotos.length;
  document.getElementById('lbImg').src = lbPhotos[lbIndex];
  document.getElementById('lbCount').textContent = (lbIndex+1) + ' / ' + lbPhotos.length;
}}
document.addEventListener('keydown', function(e){{
  if(!document.getElementById('lbOverlay').classList.contains('open')) return;
  if(e.key==='Escape') closeLightbox();
  if(e.key==='ArrowLeft') lbNav(-1);
  if(e.key==='ArrowRight') lbNav(1);
}});
</script>
'''

files = glob.glob('listing-*.html')
count = 0
for f in files:
    code = f.replace('listing-', '').replace('.html', '')
    photo_dir = f'assets/listings/{code}'
    n = len([x for x in os.listdir(photo_dir) if x.endswith('.jpg')])
    photos = [f'assets/listings/{code}/{i:02d}.jpg' for i in range(1, n+1)]

    c = open(f, encoding='utf-8').read()

    if '.lb-overlay' not in c:
        c = c.replace('</style>', LIGHTBOX_CSS + '</style>', 1)

    # add onclick to gallery images: main + side imgs, in document order = photo order 0,1,2
    imgs_in_gallery = re.findall(r'(<img src="assets/listings/%s/\d+\.jpg" alt="[^"]*">)' % code, c)
    for idx, tag in enumerate(imgs_in_gallery):
        new_tag = tag[:-1] + f' onclick="openLightbox({idx})">'
        c = c.replace(tag, new_tag, 1)
    # also make the "+N 張照片" overlay clickable to open at index 2 (third photo)
    c = re.sub(r'(<div class="more">\+\d+ 張照片</div>)', r'<div class="more" onclick="openLightbox(2)" style="cursor:pointer;">' + re.search(r'\+\d+ 張照片', c).group(0) + '</div>' if re.search(r'\+\d+ 張照片', c) else r'\1', c, count=1)

    photos_json = str(photos).replace("'", '"')
    if 'lbOverlay' not in c:
        c = c.replace('</body>', LIGHTBOX_HTML_TMPL.format(photos=photos_json) + '</body>', 1)

    open(f, 'w', encoding='utf-8').write(c)
    count += 1

print("Updated", count, "files")
