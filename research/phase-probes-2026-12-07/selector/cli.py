"""Research CLI. Standard library only. Not a hardened network service."""
import argparse,hashlib,json,sys
from pathlib import Path
from selector import from_dict,select_fixed,verify_fixed
from adaptive import Game

def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise ValueError(f'duplicate key: {k}')
        d[k]=v
    return d

def load(p):
    def bad(v):raise ValueError(f'invalid JSON constant {v}')
    return json.loads(Path(p).read_text(encoding='utf-8'),object_pairs_hook=unique,parse_constant=bad)

def digest(d):
    return hashlib.sha256(json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()

def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('action',choices=['solve','verify'])
    a.add_argument('instance',type=Path)
    a.add_argument('certificate',type=Path)
    v=a.parse_args()
    try:
        req=load(v.instance)
        M=from_dict(req['model'])
        mode=req.get('mode','fixed')
        if mode not in ('fixed','adaptive'):raise ValueError('bad mode')
        def game():return Game(M,req['bins'])
        if v.action=='solve':
            result=select_fixed(M) if mode=='fixed' else game().solve()
            cert={'version':1,'request_sha256':digest(req),'mode':mode,'proof':result}
            v.certificate.write_text(json.dumps(cert,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
            print(json.dumps({'status':result['status'],'cost':result.get('cost')},ensure_ascii=False))
            return 0
        cert=load(v.certificate)
        if type(cert['version']) is not int or cert['version']!=1 or cert['request_sha256']!=digest(req) or cert['mode']!=mode:
            raise ValueError('certificate is not bound to this request')
        ok=verify_fixed(M,cert['proof']) if mode=='fixed' else game().verify(cert['proof'])
        print('VERIFIED' if ok else 'REJECTED')
        return 0 if ok else 1
    except (ValueError,TypeError,KeyError,IndexError,AssertionError,RecursionError,OSError) as exc:
        # Distinguish invalid inputs / limits from a proved infeasibility.
        print(f'NOT VERIFIED: {exc}',file=sys.stderr)
        return 2
if __name__=='__main__':sys.exit(main())
