# ESP32-S31 Function-CoreBoard-1 独立实测

作者 **Josher**。测试于 2026 年 10 月 22–24 日完成。公开包 **v1.1**；完整报告正文保留原 v1.0 的测试口径，v1.1 增强隐私处理并整理发布入口。

单板实测，包含失败轮次与限制；非官方认证，也不是完整固件开源工程。

- 阅读：[完整报告](REPORT.md) · [HTML](index.html) · [PDF](REPORT.pdf)
- 证据：[关键数据](data/key_results.json) · [配置摘录](data/configuration_extracts.json) · [脱敏日志](logs/)
- 复核：[复现方法与限制](REPRODUCE.md) · [隐私说明](PRIVACY.md)
- 传播：[中文精华稿](ARTICLE.md) · [英文技术讨论稿](FORUM_DRAFT_EN.md)
- 项目：[GitHub 仓库](https://github.com/Jijianjun365/esp32-s31-function-coreboard-review) · [版本下载](https://github.com/Jijianjun365/esp32-s31-function-coreboard-review/releases/tag/v1.1)
- 网页：[GitHub Pages](https://jijianjun365.github.io/esp32-s31-function-coreboard-review/)（需托管部署成功后可用）

| 测试 | 开发板发送 / 读取 | 开发板接收 / 含 CRC |
|---|---:|---:|
| 纯有线单流 TCP | 152.589 Mbps | 114.594 Mbps |
| Wi-Fi STA TCP | 45.024 Mbps | 33.159 Mbps |
| SoftAP TCP，单轮 | 16.150 Mbps | 30.448 Mbps |
| USB U盘读取，64 KiB块 | 29.540 MB/s | 15.492 MB/s |

不同台架、固件配置与计时口径不能作为同条件接口排名。详细条件、未完成项及错误计数解释见完整报告。

## 本地复核

使用 Python 3.9 或更新版本，在本目录运行：

```sh
python verify_public.py
```

校验覆盖文件哈希、七组测量、9轮USB、19轮自循环、摘要算术与HTML本地链接。它证明公开包内部一致性，不构成独立硬件复测。

公开包排除参考原理图、PCB、供应商设计压缩包、出厂Flash/NVS、凭据及管理脚本，未提供完整构建源码。作品未默认授予 CC 或 MIT 等再许可，第三方设计不随稿分发。
