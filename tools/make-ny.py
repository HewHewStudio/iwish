#!/usr/bin/env python3
"""สร้าง ny/index.html จาก index.html (หน้าแยกของธีมปีใหม่ ภาพแชร์ LINE เป็นของปีใหม่)
รันใหม่ทุกครั้งที่แก้ index.html:  python3 tools/make-ny.py
ต่างจากหน้าแรกแค่: <base href="../"> (ใช้รูปและไฟล์ชุดเดียวกัน), title/og ของปีใหม่, ตัวนับ GoatCounter นับเป็น /iwish/ny/"""
import re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
s = (root / 'index.html').read_text(encoding='utf-8')
def sub(pat, new, count=1):
    global s
    s2, n = re.subn(pat, new, s, count=count, flags=re.S)
    assert n == count, (pat, n); s = s2
sub(r'<head>\n', '<head>\n<base href="../">\n')
sub(r'<title>[^<]*</title>', '<title>I Wish ✉ ส.ค.ส. ปีใหม่ 2570</title>')
sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="ส่ง ส.ค.ส. ออนไลน์ พร้อมของขวัญให้ผู้รับเลือก เล่นหน้าเว็บฟรี ไม่ต้องสมัคร">')
sub(r'<meta property="og:title" content="[^"]*">', '<meta property="og:title" content="ส.ค.ส. ปีใหม่ 2570 ✉ I Wish">')
sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="มี ส.ค.ส. พร้อมของขวัญให้คุณเลือก 1 ชิ้น แตะเพื่อเปิด · A New Year card with a gift for you to pick. Tap to open">')
sub(r'<meta property="og:url" content="[^"]*">', '<meta property="og:url" content="https://hewhewstudio.github.io/iwish/ny/">')
sub(r'<meta property="og:image" content="[^"]*">', '<meta property="og:image" content="https://hewhewstudio.github.io/iwish/og-newyear.jpg">')
sub(r"return '/iwish/';", "return '/iwish/ny/';")
(root / 'ny').mkdir(exist_ok=True)
(root / 'ny' / 'index.html').write_text(s, encoding='utf-8')
print('wrote ny/index.html')
