import json,hashlib,shutil,subprocess,sys
from pathlib import Path
p=Path('pack')
for d in ['cmd','config','app/ui/images']:(p/d).mkdir(exist_ok=True,parents=True)
(p/'manifest').write_bytes("""appname = basalt
version = 0.7.3-1
display_name = Basalt
desc = <p>在飞牛 NAS 本地运行大语言模型，支持 Basalt 与 Basalt-Ada 双引擎，按 NVIDIA 显卡自动匹配或手动选择。提供原版聊天窗口、授权目录管理、自定义模型下载源、推理参数设置及局域网 API。</p><p>适用 x86_64，需兼容的 RTX 40 或 50 系显卡及 R580 或更新驱动。项目地址 https://github.com/Bocheng8/basalt-fnos</p>
changelog = <p>首版提供双引擎、独立桌面窗口、模型管理、下载加速源和 API 密钥管理。</p>
platform = x86
source = thirdparty
maintainer = Basalt
distributor = 伯承
desktop_uidir = ui
desktop_applaunchname = basalt.main
os_min_version = 1.2.1102
disable_authorization_path = false
micro_app = true
checkport = false
ctl_stop = true
""".encode())
for name,op in dict(install_init='',upgrade_init='',install_callback='setup',upgrade_callback='setup',config_init='',config_callback='configure',uninstall_init='stop',uninstall_callback='',main='"$1"').items():
 (p/'cmd'/name).write_bytes(('#!/bin/sh\n'+('exec /bin/sh "$TRIM_APPDEST/main.sh" '+op if op else 'exit 0')+'\n').encode())
for f,data in {'config/privilege':{'defaults':{'run-as':'package'},'username':'basalt','groupname':'basalt','join-groups':['video','render']},'config/resource':{},'app/ui/config':{'.url':{'basalt.main':{'title':'Basalt','icon':'images/icon_{0}.png','type':'iframe','gatewayPrefix':'/app/basalt','gatewaySocket':'app.sock','url':'/app/basalt/','allUsers':False,'feature':{'app':{'pageOrientation':'auto','desktopMode':'auto'}}}}}}.items():
 (p/f).write_text(json.dumps(data))
for n in [64,256]:
 for f in ['ICON.PNG' if n==64 else 'ICON_256.PNG',f'app/ui/images/icon_{n}.png']:shutil.copy(f'icons/{n}.png',p/f)
shutil.copytree('web',p/'app/web',dirs_exist_ok=True)
for f in ['main.sh','server.py','sources.py','native.tar.gz','extra.tar.gz','LICENSE.basalt']:
 shutil.copy(f,p/'app')
def sha(f):
 with open(f,'rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
(p/'app/native.sha256').write_bytes(''.join(sha(f)+'  '+f+'\n' for f in ['native.tar.gz','extra.tar.gz']).encode())
subprocess.run([sys.argv[1],'build','--directory',str(p),*[str(Path(x).resolve()) if not x.startswith('--') else x for x in sys.argv[2:]]],check=True)
Path('basalt.fpk.sha256').write_bytes((sha('basalt.fpk')+'  basalt.fpk\n').encode())
