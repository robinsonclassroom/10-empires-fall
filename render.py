import builds as b
from playwright.sync_api import sync_playwright
import os
os.makedirs("dia",exist_ok=True)
acts={f"m{n}":a for n,a in b.MAIN.items()}
for n,l in b.EXTRA.items():
    for i,a in enumerate(l): acts[f"x{n}_{i}"]=a
with sync_playwright() as p:
    br=p.chromium.launch(); pg=br.new_page(viewport={"width":600,"height":340},device_scale_factor=2)
    for k,a in acts.items():
        pg.set_content('<body style="margin:0">'+a["svg"].replace('<svg ','<svg width="600" height="340" ')+'</body>'); pg.screenshot(path=f"dia/{k}.png")
    br.close()
print(len(acts))
