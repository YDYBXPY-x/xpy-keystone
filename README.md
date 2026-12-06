# XPY Keystone

面向 Android Root 环境的 KeyMint / Keybox 管理与设备认证辅助模块。

通过 WebUI 集中管理 Keybox、证书、SOTER 身份、应用作用域、PIF 机型伪装、安全补丁与系统诊断。

> 本仓库仅发布编译后的模块安装包、版本说明和问题跟踪，不提供源代码。

[用户帮助文档](https://ydybxpy-x.github.io/xpy-keystone/) · [GitHub 主站与最新版](https://github.com/YDYBXPY-x/xpy-keystone/releases/latest) · [Gitee 国内下载镜像](https://gitee.com/ydybxpy/xpy-keystone/releases/latest) · [GitHub 问题反馈](https://github.com/YDYBXPY-x/xpy-keystone/issues)

## 功能

### 认证与证书

- Keybox 安装、切换、回滚、完整性校验与吊销状态检测
- RSA / EC 证书链解析：叶证书、中间证书、有效期、序列号、Subject / Issuer
- RKP 状态查询、修复与签发
- KeyMint、Keystore2、注入器、TEE、StrongBox、SELinux 诊断

### 身份与应用

- SOTER 本地身份：多身份、按应用绑定、CPU-ID 覆盖
- 按 Android 用户维度管理作用域
- 应用作用域与 SOTER 绑定解耦，支持批量操作
- PIF：Build、system properties、Vending 分项控制
- 安全补丁同步：XP 云、Google 安全公告、按应用补丁

### 系统与维护

- 常驻公告与公告弹窗
- 模块描述状态指示
- 诊断包导出
- 完整性检测、KeyMint / Attestation Key 与 SOTER 故障排查指南
- Magisk / KernelSU / APatch 管理器原生更新

## 环境要求

| 项目 | 要求 |
| --- | --- |
| Android | 12 及以上 |
| 架构 | arm64 |
| Root | KernelSU 或 Magisk |
| 模块管理器 | 支持 Magisk 模块格式 |
| 网络 | 云端同步功能需要可访问更新服务 |

不同机型、内核、ROM 和 Root 方案存在差异，部分功能可能不可用。

## 安装

1. 模块内更新仍由 `update.json` 指向 Gitee，优先使用 Gitee 国内下载镜像；也可以从 [GitHub Releases](https://github.com/YDYBXPY-x/xpy-keystone/releases/latest) 获取主站版本。
2. 在 KernelSU / Magisk 中安装。
3. 重启设备。
4. 打开模块 WebUI，按提示完成初始化。

升级模块后建议重启一次，确保后台服务与挂载状态更新。

## 更新

模块不再内置下载、校验和安装更新，更新由模块管理器负责；模块内更新清单继续使用 Gitee 地址：

- 管理器读取模块的更新清单，检测到更高版本后在模块条目显示更新入口。
- 管理器不支持原生更新时，请手动下载 Release 包安装。
- 更新前建议备份当前配置与 Keybox。

## 常见问题

**首页字段显示横杠或为空？**  
确认模块已正确安装并重启，再打开 WebUI。首次初始化完成前部分字段为空是正常现象。

**安装时提示 `No content provider: content://...`？**  
不是模块包损坏。把 zip 复制到 `/sdcard/Download`，在管理器里选择“从存储安装”并直接选本地文件，不要用 MT 管理器的“打开方式/分享”把 `content://` 地址传给管理器。

**管理器没有显示更新按钮？**  
确认当前版本低于最新版本，且管理器支持模块原生更新；否则请手动到 Releases 下载。

**云端状态显示未连接？**  
检查设备网络能否访问更新服务，以及模块版本是否为当前版本。必要时切换网络后重新打开 WebUI。

**可以保证 Play Integrity 通过吗？**  
不能。结果取决于设备、ROM、Keybox、PIF 配置及 Google 服务端策略。

## 反馈

使用说明和常见问题请先查看[用户帮助文档](https://ydybxpy-x.github.io/xpy-keystone/)。

提交前请先搜索已有 Issue，避免重复。

请到 [GitHub Issues](https://github.com/YDYBXPY-x/xpy-keystone/issues) 或 [Gitee Issues](https://gitee.com/ydybxpy/xpy-keystone/issues) 提交，并尽量提供：

- 设备型号、Android 版本、ROM
- Root 方案与版本
- 模块版本
- 问题现象、复现步骤、预期结果
- 已脱敏的截图或诊断包

请勿公开账号、Keybox 私钥、设备序列号等敏感信息。

## 安全与免责声明

本项目仅供个人设备调试、学习与研究使用。

使用本模块可能修改系统认证相关配置，可能导致设备无法通过 Play Integrity、银行或支付应用不可用、OTA 失败、系统不稳定或数据丢失。使用者应自行承担相关风险。

禁止将本项目用于欺诈、绕过付费、侵犯他人权益或其他违法用途。

## 版权

本仓库仅分发编译后的模块产物，不提供源代码。

未经作者许可，禁止修改后发布、重新打包分发、商业使用或去除作者信息后传播。

All rights reserved.
