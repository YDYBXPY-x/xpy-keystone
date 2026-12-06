# 关于项目与反馈

## XPY Keystone 是什么

XPY Keystone 是 Android Root 环境下的 KeyMint / Keybox 管理与设备认证辅助模块。项目以编译后的模块包、用户文档和版本说明为主要交付内容；具体能力以设备当前安装版本的界面与 Release 说明为准。

## 功能范围

项目页面介绍以下功能类别：

- Keybox 与证书状态管理。
- KeyMint、Keystore2、TEE / StrongBox 与 RKP 状态查看或诊断。
- SOTER 本地身份、应用绑定和应用作用域管理。
- PIF 相关配置、补丁同步及模块诊断。

不同设备、ROM、内核、Root 管理器和应用版本的行为可能不同。界面存在的选项也可能随版本变化；文档不承诺第三方服务的认证判定结果。

## 项目平台

| 平台 | 主要用途 |
| --- | --- |
| [GitHub 主站](https://github.com/YDYBXPY-x/xpy-keystone) | 项目主页、文档源、Issue、Actions 和主 Release |
| [GitHub Pages](https://ydybxpy-x.github.io/xpy-keystone/) | 在线用户手册 |
| [Gitee 镜像](https://gitee.com/ydybxpy/xpy-keystone) | 国内下载与镜像 Issue |
| Gitee Release | 模块内更新和国内手动下载；`update.json` 保持 Gitee URL |

## 如何提交有用的反馈

按[故障排查索引](./troubleshooting/)先整理环境与现象，再提交到 [GitHub Issues](https://github.com/YDYBXPY-x/xpy-keystone/issues)。GitHub 访问不便时使用 [Gitee Issues](https://gitee.com/ydybxpy/xpy-keystone/issues)。

请尽量包括：模块版本、设备与系统信息、完整错误、发生时间、复现步骤、影响范围、已尝试操作及结果。只上传经过脱敏的诊断材料。

## 隐私与敏感数据

Keybox 和密钥状态备份可能包含私钥或设备相关敏感数据。不要把完整文件、账号口令、访问令牌、设备序列号或可识别个人的信息发到公开 Issue、群聊或网盘。

## 项目内容与授权

公开仓库用于发布编译产物、文档和问题跟踪；如需了解使用条件或分发规则，请查看仓库随版本提供的版权和说明文件。
