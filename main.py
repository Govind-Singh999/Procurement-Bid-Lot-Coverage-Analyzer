"""Compare fictional tender lot quantities with proposed bid quantities and identify uncovered, partial or excess lots."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def ident(s):
    require(isinstance(s,str) and 0 < len(s) <= 128 and bool(re.fullmatch(r'[A-Za-z0-9_.:-]+',s)), 'invalid identifier')
    return s


def integer(n,low=0,high=10**9):
    require(type(n) is int and low<=n<=high, 'invalid integer')
    return n


def number(n,low=-10**9,high=10**9):
    require(type(n) in (float,int) and low<=n<=high, 'invalid number')
    return n


def rows(x,limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x

def analyze(p):
    fields(p,'required offered')
    def quantities(data):
        out={}
        for e in rows(data):
            fields(e,'lot quantity'); k=ident(e['lot']); require(k not in out,'duplicate lot'); out[k]=integer(e['quantity'])
        return out
    required=quantities(p['required']); offered=quantities(p['offered']); require(set(offered)<=set(required),'unknown lot'); require(all(required.values()),'zero required quantity')
    details={}; covered=0
    for k,v in sorted(required.items()):
        n=offered.get(k,0); covered+=min(v,n)
        details[k]={'required':v,'offered':n,'shortfall':max(v-n,0),'excess':max(n-v,0),'status':'uncovered' if n==0 else 'partial' if n<v else 'excess' if n>v else 'complete'}
    total=sum(required.values())
    return {'lots':details,'coverage':covered/total if total else None,'required_units':total,'covered_units':covered}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(json.loads(data)),indent=2,allow_nan=False))
    except (OSError,ValueError,TypeError,KeyError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
