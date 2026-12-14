from pathlib import Path
import subprocess as sp,tarfile,json,hashlib,shutil
root=Path('runtime')
for name,(url,digest) in zip(['basalt','ada'],json.load(open('sources.json'))):
 sp.run(['curl','-fL','--retry','4',url,'-o','bundle.tgz'],check=True)
 assert 'sha256:'+hashlib.sha256(Path('bundle.tgz').read_bytes()).hexdigest()==digest
 with tarfile.open('bundle.tgz') as t:
  t.extractall(root/name,filter='data')
 binary=next(p for p in (root/name).rglob('basalt') if p.is_file() and p.parent.name=='bin')
 print(binary,list(binary.parent.parent.iterdir())[:16],flush=True)
 (root/(name+'.path')).write_text(str(binary.relative_to(root)))
 sp.run(['ldd',binary])
sp.run(['uv','pip','install','--target','runtime/libs','--python','runtime/python/bin/python3','nvidia-cublas==13.0.0.19','nvidia-cuda-runtime==13.0.48','certifi'],check=True)
for f in (root/'libs').rglob('*.so*'):
 print(f)
