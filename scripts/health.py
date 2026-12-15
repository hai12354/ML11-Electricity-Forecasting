import subprocess,sys,time,urllib.request
from pathlib import Path

def check():
    with open('outputs/server.log','w') as log:
        proc=subprocess.Popen([sys.executable,'-m','streamlit','run','app/main.py','--server.address=127.0.0.1','--server.port=8587','--server.fileWatcherType=none'],stdout=log,stderr=log)
        try:
            for _ in range(40):
                time.sleep(1)
                if proc.poll() is not None:break
                try:
                    with urllib.request.urlopen('http://127.0.0.1:8587/_stcore/health',timeout=3) as response:
                        if response.read()==b'ok':
                            Path('results/experiments/health.txt').write_text('HTTP 200 /_stcore/health ok')
                            return
                except OSError:pass
            raise RuntimeError('Xem outputs/server.log')
        finally:
            if proc.poll() is None:proc.terminate()
            proc.wait()
if __name__=='__main__':check()
