# Screenshot capture (Playwright, Python)

Write this to a temp file, fill in `SITES`, and run it. Output goes to `screenshots/` in the current working directory.

```python
from pathlib import Path
from playwright.sync_api import sync_playwright
import time

SITES = {
    'd1r1': 'https://example.com',
    # d1r2, d1r3, d2r1 ... d3r3
}
DARK_DIRECTIONS = {'d2'}  # prefixes captured with dark mode forced
OUTPUT = Path('screenshots')
OUTPUT.mkdir(exist_ok=True)

MOBILE = dict(
    viewport={'width': 390, 'height': 844},
    device_scale_factor=3,
    is_mobile=True,
    has_touch=True,
    user_agent=('Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) '
                'AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1'),
)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    for key, url in SITES.items():
        scheme = 'dark' if key[:2] in DARK_DIRECTIONS else 'light'
        for label, opts in (('desktop', {'viewport': {'width': 1280, 'height': 720}}), ('mobile', MOBILE)):
            ctx = browser.new_context(color_scheme=scheme, **opts)
            page = ctx.new_page()
            page.goto(url, wait_until='networkidle', timeout=30000)
            time.sleep(2)  # let hero animations settle
            page.screenshot(path=str(OUTPUT / f'{key}-{label}.png'))
            ctx.close()
    browser.close()
```

Then check sizes: `ls -la screenshots/*.png`. Anything under 10KB is suspect.

To embed: `base64.b64encode(Path(f).read_bytes()).decode()` and pass as `data:image/png;base64,...` in the directions JSON.

Don't add shadow effects to the PNGs. The HTML template handles them.
