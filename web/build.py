"""Put the WebAssembly module and the derivations into one page, web/index.html."""
import base64
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'python'))
import appendix  # noqa: E402
from assumptions import cell, effects, load  # noqa: E402
from one_rule_web import waiting, web_rows  # noqa: E402

TARGET = 'wasm32-unknown-unknown'
subprocess.run(['cargo', 'build', '--release', '--locked', '--target', TARGET], cwd=ROOT / 'sim', check=True)
wasm = (ROOT / 'sim' / 'target' / TARGET / 'release' / 'u20.wasm').read_bytes()
page = (ROOT / 'web' / 'template.html').read_text(encoding='utf-8')
page = page.replace('__WASM__', base64.b64encode(wasm).decode()).replace('__ORDERS__', json.dumps(web_rows(), ensure_ascii=False))
page = page.replace('__WAITING__', json.dumps(waiting(), ensure_ascii=False))
page = page.replace('__CHECK__', json.dumps(appendix.data(), ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c'))
# Lifting with one rule allows the orders of M1, and undoing has the same effect, so the simulation gives the same numbers.
ACCOUNTS = {'M1': 'Lifting; also Medeiros, waiting after N', 'A': 'Abels and Neeleman', 'M2': 'Medeiros, all waiting',
            'C1': 'Cinque, one base', 'C2': 'Cinque, marked movements', 'N2': 'No grammar, all 24 orders'}
data = load()


def row(account, name):
    change = effects(lambda flags: float(cell(data, account, flags)['fit14']))
    return f'<tr><td>{name}</td>' + ''.join(f'<td class="n">{m:+.2f}</td>' for m, _ in change).replace('-', '−') + '</tr>'


page = page.replace('__EFFECTS__', '\n'.join(row(a, n) for a, n in ACCOUNTS.items()))
(ROOT / 'web' / 'index.html').write_text(page, encoding='utf-8')
print(f'web/index.html: {len(page) // 1024} KB')
