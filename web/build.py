"""Put the WebAssembly module and the derivations into one page, web/index.html."""
import base64
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'python'))
from derivations import for_web  # noqa: E402

TARGET = 'wasm32-unknown-unknown'
subprocess.run(['cargo', 'build', '--release', '--locked', '--target', TARGET], cwd=ROOT / 'sim', check=True)
wasm = (ROOT / 'sim' / 'target' / TARGET / 'release' / 'u20.wasm').read_bytes()
page = (ROOT / 'web' / 'template.html').read_text(encoding='utf-8')
page = page.replace('__WASM__', base64.b64encode(wasm).decode()).replace('__ORDERS__', json.dumps(for_web(), ensure_ascii=False))
(ROOT / 'web' / 'index.html').write_text(page, encoding='utf-8')
print(f'web/index.html: {len(page) // 1024} KB')
