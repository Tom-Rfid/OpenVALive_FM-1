"""After fm1-base's make_site: on the web installer (install/index.html), what is only needed when something goes
wrong (the recovery link, M-VAVE's own updater, the m-bootloader option) goes at the end of the page, in orange, so
the page reads as: plug in, Install. Run: python3 install_tweak.py build/site/install/index.html [KIDS_PKG]
KIDS_PKG (the kids firmware's package, from the page: ../firmware/openvalive-fm1-kids-X.fwsc): a choice above Install,
OpenVALive or OpenVALive Kids (the same identity FM-1_023: the page loads the one chosen)."""
import re, sys

p = sys.argv[1]
KIDS = sys.argv[2] if len(sys.argv) > 2 else ''
s = open(p, encoding='utf-8').read()
if 'class="rescue"' not in s:                 # (already done: left as it is)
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
if KIDS and 'name="edition"' not in s:                                         # the edition: OpenVALive or OpenVALive Kids, above Install
    pick = ('  <p class="edition"><span data-t="edition">Edition:</span>\n'
            '    <label><input type="radio" name="edition" value="" checked> OpenVALive</label>\n'
            f'    <label><input type="radio" name="edition" value="{KIDS}"> OpenVALive Kids</label></p>\n')
    go = '  <p><button type="button" id="go" disabled data-t="install">Install</button></p>\n'
    if s.count(go) != 1:
        raise SystemExit(f'{p}: no Install button where install_tweak.py expects it')
    s = s.replace(go, pick + go, 1)
    s = s.replace('</style>', '  .edition label { margin-left: 12px; white-space: nowrap; }\n</style>', 1)
    for lang, text in (('ja', 'エディション：'), ('en', 'Edition:')):
        s = s.replace(f'  {lang}: {{\n', f'  {lang}: {{\n    edition: "{text}",\n', 1)
    js = """
/* the edition chosen (install_tweak.py): its package loaded in place of the page's own, checked the same way */
(() => {
  const own = meta.pkg;
  document.querySelectorAll('input[name="edition"]').forEach((r) => r.addEventListener("change", async () => {
    if (!r.checked) return;
    $("go").disabled = true;
    const url = r.value || own;
    try {
      const res = await fetch(url);
      if (!res.ok) throw new Error(`${url}: HTTP ${res.status}`);
      const pkg = new Uint8Array(await res.arrayBuffer());
      if (productOf(pkg) !== meta.product) { sayK("badpkg"); return; }
      const img = logicalImage(pkg);
      checkUfw(img);
      image = img;
      say(`OPENVALIVE${r.value ? " KIDS" : ""} ${meta.version}`);
      $("go").disabled = false;
    } catch (e) { sayK("loadfail", e.message); }
  }));
})();
"""
    at = s.find('<script type="module">')
    end = s.find('</script>', at)
    if at < 0 or end < 0:
        raise SystemExit(f'{p}: no module script where install_tweak.py expects it')
    s = s[:end] + js + s[end:]                   # (inside the page's module: its meta, image, checks)
open(p, 'w', encoding='utf-8').write(s)
print(f'{p}: the recovery lines at the end, in orange')
