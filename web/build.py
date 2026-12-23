"""Put the WebAssembly module and the derivations into one page, web/index.html."""
import base64
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'python'))
from assumptions import cell, effects, load  # noqa: E402
from derivations import for_web  # noqa: E402

TARGET = 'wasm32-unknown-unknown'
subprocess.run(['cargo', 'build', '--release', '--locked', '--target', TARGET], cwd=ROOT / 'sim', check=True)
wasm = (ROOT / 'sim' / 'target' / TARGET / 'release' / 'u20.wasm').read_bytes()
page = (ROOT / 'web' / 'template.html').read_text(encoding='utf-8')
page = page.replace('__WASM__', base64.b64encode(wasm).decode()).replace('__ORDERS__', json.dumps(for_web(), ensure_ascii=False))
ACCOUNTS = {'L': 'Lifting and detours', 'A': 'Abels and Neeleman', 'M1': 'Medeiros, waiting after N', 'M2': 'Medeiros, all waiting',
            'C1': 'Cinque, one base', 'C2': 'Cinque, marked movements', 'N2': 'No grammar, all 24 orders'}
data = load()


def row(account, name):
    change = effects(lambda flags: float(cell(data, account, flags)['fit14']))
    return f'<tr><td>{name}</td>' + ''.join(f'<td class="n">{m:+.2f}</td>' for m, _ in change).replace('-', '−') + '</tr>'


page = page.replace('__EFFECTS__', '\n'.join(row(a, n) for a, n in ACCOUNTS.items()))
(ROOT / 'web' / 'index.html').write_text(page, encoding='utf-8')
print(f'web/index.html: {len(page) // 1024} KB')
