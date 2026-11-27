"""Read-only comparison of Compose English resources in two verified Git refs."""
import argparse,collections,csv,json,pathlib,subprocess,xml.etree.ElementTree as E
PREFIX='composeApp/src/commonMain/composeResources/values/'
def git(*args):
    return subprocess.check_output(['git',*args])
def scan(ref):
    commit=git('rev-parse','--verify',ref+'^{commit}').decode().strip()
    paths=git('ls-tree','-r','--name-only',commit,'--',PREFIX).decode().splitlines()
    out={}
    for p in paths:
        if not p.endswith('.xml') or '/' in p[len(PREFIX):]:continue
        for n in E.fromstring(git('show',commit+':'+p)):
            if not n.get('name'):continue
            k=(n.tag,n.get('name'))
            if k in out:raise ValueError(f'duplicate {k}')
            out[k]=(p[len(PREFIX):],n)
    if not out:raise ValueError(f'No English resources at {ref}')
    return commit,out
def sig(n):
    return (n.tag,tuple(sorted(n.attrib.items())),n.text or '',tuple((sig(c),c.tail or '') for c in n))
def xml(n):
    return E.tostring(n,encoding='unicode').strip() if n is not None else ''
def main():
    p=argparse.ArgumentParser()
    p.add_argument('old_ref');p.add_argument('new_ref');p.add_argument('--report',type=pathlib.Path)
    args=p.parse_args()
    old_sha,old=scan(args.old_ref);new_sha,new=scan(args.new_ref)
    changes=[]
    for key in sorted(set(old)|set(new)):
        a,b=old.get(key),new.get(key)
        if a and b and sig(a[1])==sig(b[1]) and a[0]==b[0]:continue
        status='added' if a is None else 'removed' if b is None else 'moved' if sig(a[1])==sig(b[1]) else 'changed'
        changes.append(dict(status=status,type=key[0],key=key[1],old_file=a[0] if a else '',new_file=b[0] if b else '',old_english=xml(a[1]) if a else '',new_english=xml(b[1]) if b else ''))
    print(json.dumps(dict(old_commit=old_sha,new_commit=new_sha,old_total=len(old),new_total=len(new),unchanged=len(set(old)&set(new))-sum(x['status'] in ('changed','moved') for x in changes),changes=dict(collections.Counter(x['status'] for x in changes))),indent=2))
    if args.report:
        with args.report.open('x',encoding='utf-8-sig',newline='') as f:
            w=csv.DictWriter(f,fieldnames=['status','type','key','old_file','new_file','old_english','new_english']);w.writeheader();w.writerows(changes)
if __name__=='__main__':main()
