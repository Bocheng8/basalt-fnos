"""Inspect the actual signed native artifact, including its nested executable modes."""
import hashlib
import json
from pathlib import Path
import tarfile

ROOT=Path(__file__).resolve().parent
with tarfile.open(ROOT/'basalt.fpk') as outer:
    names=outer.getnames()
    assert 'META-INF/signature.json' in names
    checksums=json.load(outer.extractfile('META-INF/checksums.json'))
    for item in checksums['files']:
        digest=hashlib.sha256()
        with outer.extractfile(item['path']) as f:
            for block in iter(lambda:f.read(4*1024*1024),b''):digest.update(block)
        assert digest.hexdigest()==item['sha256'],item['path']
    fields={k.strip():v.strip() for line in outer.extractfile('manifest').read().decode().splitlines() if '=' in line for k,v in [line.split('=',1)]}
    assert fields['appname']=='basalt' and fields['version']=='0.7.3-1'
    assert fields['maintainer']=='Basalt' and fields['distributor']=='伯承'
    assert 'install_dep_apps' not in fields
    resources=json.load(outer.extractfile('config/resource'));assert 'docker-project' not in resources
    privilege=json.load(outer.extractfile('config/privilege'));assert privilege['defaults']['run-as']=='package'
    for name in names:
        assert not name.endswith(('.key','.csr')) and '.private' not in name
    found=set();entry=None
    with tarfile.open(fileobj=outer.extractfile('app.tgz'),mode='r|gz') as app:
        for item in app:
            found.add(item.name)
            assert '/docker/' not in item.name and '.private' not in item.name and not item.name.endswith('.key')
            if item.name.endswith('ui/config'):
                entry=json.load(app.extractfile(item))['.url']['basalt.main']
    assert entry['gatewaySocket']=='app.sock' and entry['gatewayPrefix']=='/app/basalt'
    for n in ('native.tar.gz','extra.tar.gz','web/app.js','web/sdk.js','web/guide/4.jpg','web/support/wechat.png'):
        assert any(f.endswith(n) for f in found),n
print('Signed FPK contents verified')
