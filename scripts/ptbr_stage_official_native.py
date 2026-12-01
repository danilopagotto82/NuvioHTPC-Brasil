import pathlib,hashlib,zipfile,json
R=pathlib.Path(__file__).resolve().parents[1]
zpath=R/'.local-tools/upstream-v1.17.0/Nuvio.zip'
expected='04cd691253f22185c2e2cb5f50b485346365bead084473bbcf7fd0028cd713e5'
assert hashlib.file_digest(zpath.open('rb'),'sha256').hexdigest()==expected
dest=R/'composeApp/build/native'
engines=['player_bridge.dll','nuvio_engine.dll','libquickjs.dll','nuvio_whisper.dll','nuvio-usenet.exe']
manifest={}
with zipfile.ZipFile(zpath) as z:
 def put(src,target):
  assert target.resolve().is_relative_to(dest.resolve())
  data=z.read(src)
  target.parent.mkdir(parents=True,exist_ok=True)
  if target.exists() and target.read_bytes()!=data:
   raise RuntimeError(f'Refusing to overwrite different build output: {target}')
  target.write_bytes(data)
  manifest[target.relative_to(dest).as_posix()]=hashlib.sha256(data).hexdigest()
 runtime=z.read('Nuvio/runtime-files.txt').decode('utf-8-sig').splitlines()
 for name in runtime:
  assert pathlib.PurePosixPath(name).name==name
  put('Nuvio/'+name,dest/'windows-runtime'/name)
 put('Nuvio/runtime-files.txt',dest/'windows-runtime/runtime-files.txt')
 for name in engines:put('Nuvio/'+name,dest/'windows'/name)
 prefix='Nuvio/lib/python3.14/'
 index=z.read(prefix+'python-lib-files.txt').decode('utf-8-sig').splitlines()
 for name in index+['python-lib-files.txt']:
  assert '..' not in pathlib.PurePosixPath(name).parts
  put(prefix+name,dest/'windows-pylib'/name)
for name in ['libmpv-2.dll','WebView2Loader.dll','vsscript.dll']:
 assert (dest/'windows-runtime'/name).is_file()
for p,h in manifest.items():assert hashlib.file_digest((dest/p).open('rb'),'sha256').hexdigest()==h
out=R/'.local-tools/native-stage-manifest.json'
out.write_text(json.dumps(dict(source_sha256=expected,files=manifest),indent=2)+'\n',encoding='utf-8')
print('STAGED_AND_VERIFIED',len(manifest),'files from exact official release')
