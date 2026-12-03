"""After fm1-base's make_site: on the web installer (install/index.html), what is only needed when something goes
wrong (the recovery link, M-VAVE's own updater, the m-bootloader option) goes at the end of the page, in orange, so
the page reads as: plug in, Install. Run: python3 install_tweak.py build/site/install/index.html"""
import re, sys

p = sys.argv[1]
s = open(p, encoding='utf-8').read()
if 'class="rescue"' in s:
    sys.exit(0)                                  # (already done)
m = re.search(r'  <p class="small"><span data-t="brick"></span>.*?</div>\n', s, flags=re.S)
if not m or 'id="mbootopt"' not in m.group(0) or 'data-t="back"' not in m.group(0):
    raise SystemExit(f'{p}: the recovery lines are not where install_tweak.py expects them (fm1-base changed?)')
block = m.group(0)
s = s[:m.start()] + s[m.end():]
box = ('  <section class="rescue">\n    <h2 data-t="rescueh">Only if something does not work</h2>\n'
       + ''.join('  ' + line + '\n' for line in block.rstrip('\n').split('\n')) + '  </section>\n')
s = s.replace('  <p><a href="../" data-t="manual">', box + '  <p><a href="../" data-t="manual">', 1)
css = ('  .rescue { border: 2px solid #e8742a; border-radius: 10px; padding: 2px 16px 8px; margin: 40px 0 16px; }\n'
       '  .rescue h2 { color: #e8742a; margin: 14px 0 10px; }\n')
s = s.replace('</style>', css + '</style>', 1)
for lang, text in (('ja', 'うまくいかないときだけ'), ('en', 'Only if something does not work')):
    a = f'  {lang}: {{\n'
    if s.count(a) != 1:
        raise SystemExit(f'{p}: no "{a.strip()}" texts')
    s = s.replace(a, a + f'    rescueh: "{text}",\n', 1)
# "Back to the stock firmware" is now above these lines
s = s.replace('use \\"Back to the stock firmware\\" below,', 'use \\"Back to the stock firmware\\" above,', 1)
s = s.replace('このページ下の「純正ファームウェアに戻す」', 'このページ上の「純正ファームウェアに戻す」', 1)
if s.count('class="rescue"') != 1:
    raise SystemExit(f'{p}: the box was not placed')
open(p, 'w', encoding='utf-8').write(s)
print(f'{p}: the recovery lines at the end, in orange')
