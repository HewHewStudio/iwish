#!/usr/bin/env python3
"""สร้างหน้าทดสอบ test/ (และ test/ny/) จาก index.html ปัจจุบัน
ไม่แตะไฟล์หน้าจริง: รูปและเสียงคัดลอกไว้ใน test/ ทั้งหมด, ไม่นับสถิติ, ไม่ให้ Google เก็บ
รัน: python3 tools/make-test.py <โฟลเดอร์ปลายทาง>   (ค่าเริ่มต้น: ./test)"""
import re, sys, shutil, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else root / 'test'
T = 'https://hewhewstudio.github.io/iwish/test/'
src = (root / 'index.html').read_text(encoding='utf-8')
def sub(s, pat, new, count=1):
    s2, n = re.subn(pat, new, s, count=count, flags=re.S); assert n == count, (pat, n); return s2
s = src
a = s.index('<!-- นับคนเข้าเว็บ (GoatCounter)'); b = s.index('</body>'); s = s[:a] + s[b:]          # ไม่นับสถิติ
s = sub(s, r'<head>\n', '<head>\n<meta name="robots" content="noindex, nofollow">\n')
s = sub(s, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{T}">')
s = sub(s, r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{T}og.jpg">')
s = sub(s, r'<title>([^<]*)</title>', r'<title>[ทดสอบ] \1</title>')
assert 'gc.zgo.at' not in s
# ny
n = sub(s, r'<head>\n', '<head>\n<base href="../">\n')
n = sub(n, r'<title>[^<]*</title>', '<title>[ทดสอบ] I Wish ✉ ส.ค.ส. ปีใหม่ 2570</title>')
n = sub(n, r'<meta name="description" content="[^"]*">', '<meta name="description" content="ส่ง ส.ค.ส. ออนไลน์ พร้อมของขวัญให้ผู้รับเลือก เล่นหน้าเว็บฟรี ไม่ต้องสมัคร">')
n = sub(n, r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="ส.ค.ส. ปีใหม่ 2570 ✉ I Wish">')
n = sub(n, r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="มี ส.ค.ส. พร้อมของขวัญให้คุณเลือก 1 ชิ้น แตะเพื่อเปิด · A New Year card with a gift for you to pick. Tap to open">')
n = sub(n, r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{T}ny/">')
n = sub(n, r'<meta property="og:image" content="[^"]*">', f'<meta property="og:image" content="{T}og-newyear.jpg">')
(out / 'ny').mkdir(parents=True, exist_ok=True)
(out / 'index.html').write_text(s, encoding='utf-8'); (out / 'ny' / 'index.html').write_text(n, encoding='utf-8')
files = set(re.findall(r'(?<![\w/.])((?:img|snd)/[\w.-]+\.(?:webp|png|jpg|mp3))', src)) | {'icon.png', 'apple-touch-icon.png', 'og.jpg', 'og-newyear.jpg', 'version.txt'}
for f in sorted(files):
    p = root / f
    if not p.exists(): print('missing', f); continue
    (out / f).parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, out / f)
print('wrote', out, len(files), 'files')
