"""Reproduce the 12 bound CLI certificates and the detached-certificate test."""
import subprocess,sys,json
from pathlib import Path
BASE=Path(__file__).resolve().parent
def run():
    args=[sys.executable,'-S','-B',str(BASE/'cli.py')]
    rows=[]
    for p in sorted((BASE/'instancias').glob('*.json')):
        dst=BASE/'certificados'/p.name
        a=subprocess.run(args+['solve',str(p),str(dst)],capture_output=True,text=True,timeout=60)
        b=subprocess.run(args+['verify',str(p),str(dst)],capture_output=True,text=True,timeout=60)
        if a.returncode or b.returncode:raise RuntimeError((a.stderr,b.stderr))
        rows.append({'name':p.stem,'solve':json.loads(a.stdout),'verify':b.stdout.strip()})
    a=subprocess.run(args+['verify',str(BASE/'instancias'/'binary_drift16.json'),str(BASE/'certificados'/'binary_stable16.json')],capture_output=True,text=True,timeout=60)
    if a.returncode==0:raise RuntimeError("detached certificate accepted")
    return {'instances':rows,'detached_certificate_rejected':True}
if __name__=='__main__':
    r=run();(BASE/'cli_controles.json').write_text(json.dumps(r,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(r,indent=2,ensure_ascii=False))
