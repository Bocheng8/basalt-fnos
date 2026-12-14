# Basalt for fnOS

[项目主页](https://github.com/Bocheng8/basalt-fnos) · [安装包](https://github.com/Bocheng8/basalt-fnos/releases/latest) · 开发者 Basalt · 发布者 伯承

在 x86_64 飞牛 NAS 桌面使用独立的 Basalt 窗口。管理页和原版聊天页面通过统一网关 /app/basalt/ 和 app.sock 访问，限管理员使用。安装包内置 Python、两个 Linux 引擎、运行库及 Web UI。无需 Docker。需为解压和模型文件预留足够空间。

## 开始使用

1. 在飞牛应用中心手动安装 basalt.fpk，在应用设置中授权可读写模型目录，再打开桌面窗口。
2. 首页查看显卡编号。自动模式按计算能力选择 [Basalt 0.7.3](https://github.com/jesdga95/basalt/tree/v0.7.3)（12.0，RTX 50 系）或 [Basalt-Ada 0.7.3-ada.4](https://github.com/KurrynDev13/Basalt-Ada/tree/v0.7.3-ada.4)（8.9，RTX 40 系）。也可手动选分支。需要 NAS 安装 R580 或更新的兼容驱动，且应用用户可以运行 nvidia-smi 并访问 GPU。没有兼容显卡时仍可进入管理页。
3. 将受支持的 .basalt 模型放入授权目录，点击扫描并导入，或在模型管理中填写仓库和文件名下载。仅支持对应引擎可读取的模型格式和架构，下载示例以 Blackwell 上游为准。下载模型需要网络环境支持，否则可能导致下载失败。
4. 默认使用 Hugging Face。添加自定义加速源时填写兼容 Hugging Face 的公开 HTTPS 根地址，可包含路径前缀。下载地址为 根地址/作者/仓库/resolve/main/文件名。请使用可信来源。选择后自动保存，删除当前自定义源会恢复内置源。仅支持无需登录的文件，暂不支持断点续传。
5. 保存推理参数后加载模型。进入聊天使用原版 Web 界面。模型文件始终保留在授权目录，删除操作会删除所选文件。
6. 可在 API 服务中开启局域网监听，默认端口 8788，仅在可信网络内使用。OpenAI 客户端使用 http://NAS-IP:8788/v1 和界面提供的密钥。Anthropic 请求使用 /v1/messages 和 x-api-key。桌面管理页面不通过此端口提供。
7. 设置提供目录、日志、教程与赞赏支持。

## 运行环境与许可

上游代码使用 MIT，完整许可证、第三方声明和 CUDA 组件许可随包提供。NVIDIA 驱动不随包分发。安装时仅对应用私有引擎设置 GNU 加载路径，不修改系统库。sources.json 记录两个上游发行文件与校验值。运行环境构建、测试见 .github/workflows。将 native.tar.gz、extra.tar.gz 放在项目根目录，准备好 icons 和 web/guide 后使用 Python 3.12 运行 python package.py fnpack --nosign。开发者发布签名只在本机进行。

无 GPU 的 Linux 测试只能验证依赖、启动和管理功能，真实模型效果、显存需求和性能取决于硬件及模型。
