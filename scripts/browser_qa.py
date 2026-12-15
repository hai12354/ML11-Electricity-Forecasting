"""Chụp Chromium trên ứng dụng Streamlit thật. Chạy bằng môi trường có Playwright."""
import os,sys,subprocess,time,json,urllib.request
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path('reports/ui_preview')
out.mkdir(exist_ok=True,parents=True)
env=os.environ.copy()
env['PYTHONPATH']=os.pathsep.join([str(Path('.packages').resolve()),str(Path.cwd())])
python=os.environ.get('ML11_PYTHON',r'E:\anaconda3\envs\ml11\python.exe')
url='http://127.0.0.1:8589'
pages=['Tổng quan','Phân tích dữ liệu','Phân cụm khách hàng','So sánh mô hình','Dự báo 24 giờ','Đánh giá và phân tích lỗi','Giới thiệu và tiến độ']
dims=[(1440,900),(390,844),(1920,1080),(1366,768),(768,1024)]
def capture(browser,w,h,log):
    page=browser.new_page(viewport=dict(width=w,height=h),locale='vi-VN',device_scale_factor=1)
    page.set_default_timeout(35000)
    errors=[]
    page.on('pageerror',lambda msg:errors.append(str(msg)))
    page.goto(url)
    for i,name in enumerate(pages):
        t=time.perf_counter()
        if i:
            # Bấm nhãn menu thật. Streamlit thu gọn thanh điều hướng trên thiết bị hẹp.
            side=page.locator('[data-testid="stSidebar"]')
            if side.get_attribute('aria-expanded')=='false' or side.bounding_box()['x']< -100:
                page.mouse.click(42,39)
                page.wait_for_timeout(550)
                if i==1:page.screenshot(path=out/f'sidebar_{w}.png')
            page.locator('[data-testid="stSidebar"] label').filter(has_text=name).first.click()
        page.locator('h1').filter(has_text=name).first.wait_for()
        page.locator(f'#ready-{i}').wait_for(state='attached')
        page.wait_for_timeout(700)
        if w<=768:
            side=page.locator('[data-testid="stSidebar"]')
            if side.get_attribute('aria-expanded')=='true':
                side.hover()
                page.mouse.click(side.bounding_box()['width']-42,39)
                page.wait_for_timeout(450)
        if i<6:page.locator('canvas, .vega-embed svg').first.wait_for(state='attached')
        page.wait_for_timeout(700)
        page.mouse.move(1,1)
        page.evaluate("document.querySelector('[data-testid=stMain]').scrollTop=0")
        page.wait_for_timeout(200)
        data=page.evaluate("""() => {
          const el=document.querySelector('[data-testid=stMain]');
          const box=document.querySelector('[data-testid=stMainBlockContainer]');
          const clipped=[...document.querySelectorAll('.tile, h1, h3, .hint, .brand')].filter(n=>n.getBoundingClientRect().right>0 && n.clientWidth && n.scrollWidth>n.clientWidth+2).map(n=>n.innerText);
          return {overflow:Math.max(el.scrollWidth-el.clientWidth,box.scrollWidth-box.clientWidth),clipped,charts:document.querySelectorAll('canvas').length,alerts:[...document.querySelectorAll('[data-testid=stException], [data-testid=stAlertContainer]')].map(n=>n.innerText)}
        }""")
        data.update(width=w,height=h,page=i+1,seconds=round(time.perf_counter()-t,2),errors=errors.copy())
        log.append(data)
        print(data,flush=True)
        page.screenshot(path=out/f'{i+1:02}_{w}x{h}.png')
        (out/'qa.json').write_text(json.dumps(log,ensure_ascii=False,indent=2),encoding='utf8')
        if i==4 and w==1440:
            page.get_by_role('button',name='Xem dự báo').click()
            page.wait_for_timeout(800)
            with page.expect_download() as f:page.get_by_role('button',name='Tải CSV').first.click()
            f.value.save_as(out/'forecast.csv')
            assert len((out/'forecast.csv').read_text(encoding='utf-8-sig').splitlines())==25
        if i==5 and w==1440:
            page.get_by_role('tab',name='Giáng sinh').click()
            page.wait_for_timeout(600)
            page.screenshot(path=out/'christmas.png')
    page.close()
def main():
    server=subprocess.Popen([python,'-m','streamlit','run','app/main.py','--server.address=127.0.0.1','--server.port=8589','--server.fileWatcherType=none'],env=env,stdout=open('outputs/streamlit_v2.log','w'),stderr=subprocess.STDOUT)
    try:
        for _ in range(80):
            try:
                if urllib.request.urlopen(url+'/_stcore/health',timeout=2).read()==b'ok':break
            except OSError:time.sleep(1)
        else:raise RuntimeError('Streamlit chưa sẵn sàng')
        log=[]
        with sync_playwright() as p:
            browser=p.chromium.launch()
            try:
                for w,h in dims:
                    if len(sys.argv)>1 and str(w) not in sys.argv[1:]:continue
                    capture(browser,w,h,log)
            except Exception:
                for ctx in browser.contexts:
                    for page in ctx.pages:
                        page.screenshot(path=out/'debug.png')
                        print(page.locator('body').inner_text()[:1200])
                raise
            finally:browser.close()
    finally:server.terminate();server.wait()
if __name__=='__main__':main()
