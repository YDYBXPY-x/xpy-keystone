# XPY Keystone

> **项目主站：GitHub** · **国内下载镜像：Gitee** · **模块内更新：继续使用 Gitee**

XPY Keystone 是面向 Android Root 设备的 KeyMint / Keybox 管理与设备认证辅助模块。它通过 WebUI 提供证书状态查看、Keybox 管理、SOTER 身份与应用作用域设置，以及系统诊断等功能。

## ⚠️ X5.0 签名变更，需先卸载再安装

本版模块签名与旧版不同，**不能覆盖安装**。请按顺序操作：

1. 在模块管理器中卸载旧的 XPY Keystone（以及伴生模块 XPY Keystone MFR Hook，如果装过）
2. 重启设备
3. 安装 X5.0 主模块与同版本伴生模块，再重启一次

卸载不会清除 Keybox、应用作用域配置和 SOTER 身份材料，重装后仍可继续使用。

<div align="center">

[用户手册](https://ydybxpy-x.github.io/xpy-keystone/) · [GitHub 项目主站](https://github.com/YDYBXPY-x/xpy-keystone) · [GitHub 主 Release](https://github.com/YDYBXPY-x/xpy-keystone/releases) · [Gitee 国内下载镜像](https://gitee.com/ydybxpy/xpy-keystone/releases) · [项目说明与反馈](https://ydybxpy-x.github.io/xpy-keystone/about)

</div>

## 按你的目的开始

| 目标 | 建议入口 |
| --- | --- |
| 首次安装或升级 | [安装与更新指南](https://ydybxpy-x.github.io/xpy-keystone/guide/installation) |
| 第一次打开 WebUI | [首次启动检查](https://ydybxpy-x.github.io/xpy-keystone/guide/first-run) |
| 检查或同步 Keybox | [证书与 Keybox 指南](https://ydybxpy-x.github.io/xpy-keystone/guide/keybox) |
| 设置目标应用 | [应用作用域指南](https://ydybxpy-x.github.io/xpy-keystone/guide/app-scope) |
| 备份或恢复 | [备份与恢复指南](https://ydybxpy-x.github.io/xpy-keystone/guide/backup) |
| Integrity、Attestation Key 或 SOTER 报错 | [认证故障排查](https://ydybxpy-x.github.io/xpy-keystone/troubleshooting/integrity-and-soter) |
| 其他问题 | [FAQ](https://ydybxpy-x.github.io/xpy-keystone/faq/) · [故障排查索引](https://ydybxpy-x.github.io/xpy-keystone/troubleshooting/) |
| 准备诊断材料或提交反馈 | [诊断与反馈材料准备](https://ydybxpy-x.github.io/xpy-keystone/diagnostics) |

## 项目能做什么

### Keybox 与认证状态

- 查看当前证书与 Keybox 状态，并通过 WebUI 执行模块支持的同步、切换和回滚操作。
- 查看证书链相关信息与有效期；具体字段以安装版本和设备实现为准。
- 查看 RKP、KeyMint、Keystore2、TEE / StrongBox 等状态与诊断信息。

### 应用身份与作用域

- 管理应用作用域与 SOTER 身份绑定。
- 按 Android 用户管理目标应用。
- 对支持的应用逐项调整配置并复测，减少批量改动带来的定位困难。

### 系统维护

- 查看模块状态和云端连接状态。
- 导出脱敏诊断信息，辅助定位设备、系统或应用侧问题。
- 使用模块管理器执行模块安装和更新。

## 下载与更新：平台分工

| 用途 | 平台 | 说明 |
| --- | --- | --- |
| 项目主页、Issue、文档、主 Release | [GitHub](https://github.com/YDYBXPY-x/xpy-keystone) | 项目主站和版本发布源 |
| 国内手动下载 | [Gitee Releases](https://gitee.com/ydybxpy/xpy-keystone/releases) | 同步 GitHub 的同版本安装包，便于国内下载 |
| 模块内更新 | Gitee | `update.json` 的下载地址和 changelog 地址保持指向 Gitee |

每次双端发布应使用同一个 ZIP，并核对两端的 SHA-256。若下载不稳定，优先使用 Gitee 镜像；需要确认主发布记录时查看 GitHub Release。

## 安装与更新

### 首次安装

1. 阅读当前版本 Release 说明，确认设备满足其中的系统与架构要求。
2. 日常下载优先使用 [Gitee 国内镜像](https://gitee.com/ydybxpy/xpy-keystone/releases/latest)；也可从 [GitHub 主 Release](https://github.com/YDYBXPY-x/xpy-keystone/releases/latest) 获取。
3. 在 KernelSU / Magisk 等兼容管理器中选择本地 ZIP 安装，并按提示重启。
4. 打开 WebUI，等待首次初始化结束，再检查状态。

### 已安装模块的更新

模块内更新清单继续使用 Gitee 地址。管理器显示更新入口时，按管理器流程操作；没有更新入口时，从 Gitee Release 下载 ZIP，再通过管理器安装。升级前建议备份配置；含 Keybox 的备份须留在受控的本机位置。

完整步骤见[安装与更新指南](https://ydybxpy-x.github.io/xpy-keystone/guide/installation)。

## 排查原则

1. 先记录**完整错误、发生时间、模块版本和影响范围**。
2. 先查看 WebUI 状态和诊断，再判断问题属于模块、设备系统、测试应用还是服务端判定。
3. 一次只改一个配置，操作后立即复测；无法确认效果时先回滚。
4. 不因单条检测输出清除 KeyMint 持久状态，不公开上传私钥或完整备份。
5. 按[故障排查索引](https://ydybxpy-x.github.io/xpy-keystone/troubleshooting/)逐项检查，仍需帮助时再提交 Issue。

## 反馈与协作

- 功能、Bug 和使用问题：优先提交 [GitHub Issues](https://github.com/YDYBXPY-x/xpy-keystone/issues)。
- 访问 GitHub 不便时，可使用 [Gitee Issues](https://gitee.com/ydybxpy/xpy-keystone/issues)。
- 反馈内容建议包含设备型号、Android / ROM、Root 方案、模块版本、复现步骤、预期与实际结果，以及已脱敏的诊断材料。
- 发布、文档源与工作流以 GitHub 主站为准；Gitee 用于同步镜像和国内下载。

**隐私提醒：**公开提交前移除账号、Keybox 私钥、设备序列号、访问令牌和其他个人信息。不要把完整 Keybox 或密钥状态备份上传到 Issue、群聊或网盘。

## 范围与说明

本项目仅发布编译后的模块产物、文档和版本说明，不在此仓库发布模块源代码。文档用于说明通用操作路径；不同版本的界面名称可能略有差异，请以设备当前 WebUI 和对应 Release 说明为准。文档更新时间以页面显示为准。
