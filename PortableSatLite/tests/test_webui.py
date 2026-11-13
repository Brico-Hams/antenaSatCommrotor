#!/usr/bin/env python3
"""Loads the real firmware/data/index.html against the mock API in headless Chromium: no console errors, passes listed, tracking starts, mobile layout has no horizontal overflow."""
import subprocess, time, sys, os, json
from playwright.sync_api import sync_playwright
root = os.path.dirname(os.path.abspath(__file__)); os.makedirs(root + '/out', exist_ok=True)
srv = subprocess.Popen([sys.executable, root + '/mock_server.py', '8765']); time.sleep(5)   # pass table is computed at start
errs = []
try:
    with sync_playwright() as p:
        browser_path = os.environ.get('CHROMIUM') or ('/opt/pw-browsers/chromium' if os.path.exists('/opt/pw-browsers/chromium') else None)
        b = p.chromium.launch(executable_path=browser_path, args=['--no-sandbox'])
        pg = b.new_page(viewport={'width': 390, 'height': 900}, device_scale_factor=2); pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None); pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.add_init_script("""
            window.spoken = [];
            window.speechSynthesis.speak = utterance => spoken.push({text: utterance.text, lang: utterance.lang});
        """)
        pg.goto('http://127.0.0.1:8765/'); pg.wait_for_selector('#pl tr', timeout=20000)
        rows = pg.locator('#pl tr').count(); pg.locator('#pl button').first.click(); pg.wait_for_timeout(2500)
        ov = pg.evaluate('document.documentElement.scrollWidth - document.documentElement.clientWidth'); trk = pg.inner_text('#tgt'); dop = pg.inner_text('#dr')
        pg.screenshot(path=root + '/out/ui_mobile.png', full_page=True)
        assert pg.evaluate('spoken.length') == 0
        pg.click('#speak')
        assert pg.evaluate("spoken[0].lang === 'es' && spoken[0].text.startsWith('Azimut mecánico:')")
        pg.click('#lang')
        en = pg.locator('h2').first.inner_text()
        pg.click('#speak')
        assert pg.evaluate("spoken[1].lang === 'en' && spoken[1].text.startsWith('Mechanical azimuth:')")
        pg.route('**/api/state', lambda route: route.fulfill(body='offline'))
        pg.wait_for_function('!stateOnline')
        pg.click('#speak')
        assert pg.evaluate("spoken[2].text === 'No current rotor status.'")
        b.close()
    print(f"passes rows={rows}, horizontal overflow={ov}px, target after Track='{trk}', RX Doppler='{dop}', EN toggle h2='{en}', console errors={errs}")
    assert rows >= 1 and ov <= 0 and not errs and trk != '--'
finally: srv.terminate()
