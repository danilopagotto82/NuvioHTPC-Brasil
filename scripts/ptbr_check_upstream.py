import argparse,csv,json,pathlib,re,subprocess,sys
from ptbr_upstream_diff import scan,sig,xml
ROOT=pathlib.Path(__file__).resolve().parents[1]
def cmd(*args):return subprocess.check_output(args,text=True,cwd=ROOT,encoding='utf-8').strip()
def main():
    p=argparse.ArgumentParser(description='Read-only upstream release monitor; never pushes or publishes')
    p.add_argument('--report',type=pathlib.Path,default=ROOT/'docs-ptbr/upstream-update-review.csv')
    a=p.parse_args()
    base=json.loads((ROOT/'docs-ptbr/upstream-base.json').read_text(encoding='utf-8'))
    release=json.loads(cmd('gh','api','repos/'+base['repo']+'/releases/latest'))
    tag=release['tag_name']
    if release.get('draft') or release.get('prerelease') or not re.fullmatch(r'v[0-9]+\.[0-9]+\.[0-9]+',tag):raise ValueError('Not a recognized stable release tag')
    if tag==base['tag']:
        print(json.dumps({'status':'UP_TO_DATE','tag':tag,'base_commit':base['commit']}));return
    # Resolve and fetch the tag from the exact upstream; no force, no working tree modifications.
    url='https://github.com/'+base['repo']+'.git'
    ref='refs/ptbr-audit/'+tag
    subprocess.check_call(['git','fetch','--depth=1','--no-tags',url,'refs/tags/'+tag+':'+ref],cwd=ROOT)
    old_sha,old=scan(base['commit']);new_sha,new=scan(ref)
    if old_sha!=base['commit']:raise ValueError('Base SHA mismatch')
    rows=[]
    for key in sorted(set(old)|set(new)):
        prev,next_=old.get(key),new.get(key)
        if prev and next_ and prev[0]==next_[0] and sig(prev[1])==sig(next_[1]):continue
        status='added' if prev is None else 'removed' if next_ is None else 'moved' if sig(prev[1])==sig(next_[1]) else 'changed'
        rows.append(dict(status=status,type=key[0],key=key[1],old_file=prev[0] if prev else '',new_file=next_[0] if next_ else '',old_english=xml(prev[1]) if prev else '',new_english=xml(next_[1]) if next_ else ''))
    with a.report.open('x',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=['status','type','key','old_file','new_file','old_english','new_english']);w.writeheader();w.writerows(rows)
    print(json.dumps({'status':'REVIEW_REQUIRED','new_tag':tag,'new_commit':new_sha,'changed_resources':len(rows),'report':str(a.report)},indent=2))
if __name__=='__main__':main()
