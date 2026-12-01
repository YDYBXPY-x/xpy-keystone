# XPY Keystone

Android Root 环境下的 KeyMint / Keybox 管理与设备认证辅助模块。

通过 WebUI 管理 Keybox、证书、机型伪装、SOTER 身份、应用作用域、安全补丁和设备诊断。

[下载最新版](https://gitee.com/ydybxpy/xpy-keystone/releases/latest) · [提交问题或需求](https://gitee.com/ydybxpy/xpy-keystone/issues) · [查看更新公告](https://gitee.com/ydybxpy/xpy-keystone/releases)

## 功能

- Keybox 安装、切换、校验、备份、吊销检测
- RSA / EC 证书链、有效期、序列号、签发者查看
- PIF 机型伪装：Build、Props、Vending 分项控制
- SOTER 本地身份：多身份、按应用绑定、CPU-ID 覆盖
- 应用作用域：按应用、按 Android 用户管理
- 安全补丁同步：XP 云、Google 公告、按应用补丁
- KeyMint、Keystore2、注入器、TEE、SELinux 诊断
- 模块内检查更新、公告、诊断包导出

## 环境要求

- Android 12 及以上
- 已解锁 Bootloader 并获取 Root
- KernelSU 或 Magisk
- 建议 arm64 设备

不同机型、内核和系统版本差异较大，不保证所有功能可用。

## 安装与升级

1. 从 [Releases](https://gitee.com/ydybxpy/xpy-keystone/releases/latest) 下载最新模块 zip。
2. 在 KernelSU / Magisk 中安装。
3. 重启设备。
4. 打开模块 WebUI，按提示完成初始化。

升级模块后建议重启一次。

## 使用提醒

- Keybox 请使用合法来源，不要购买或传播来源不明的证书。
- RKP 修复/签发有风险，仅部分设备支持；结果不确定时不要反复重试。
- 清除 GMS 缓存只用于刷新 Play 商店/GMS 状态，不保证解决设备认证问题。
- 修改认证相关配置可能影响银行、支付、OTA 和部分应用，请先备份。
- 本项目不保证 Play Integrity、银行或支付应用一定通过认证。

## 常见问题

**首页显示横杠或没有数据？**  
确认模块版本是 5.11 及以上，安装后重启一次，再打开 WebUI。

**更新后提示“正在清理更新”？**  
新版本第一次打开会清理一次，之后同一版本不会重复弹出。

**能保证设备认证通过吗？**  
不能。结果取决于设备、ROM、Keybox、Google 服务端策略和 PIF 配置。

## 反馈

请到 [Issues](https://gitee.com/ydybxpy/xpy-keystone/issues) 提交，尽量附上：

- 手机型号、Android 版本、ROM
- Root 方案和版本
- 模块版本
- 问题现象、复现步骤
- 已脱敏的截图或诊断包

请勿公开账号、证书私钥、设备序列号等敏感信息。

详细公告：酷安搜索「XPY Keystone」

## 免责声明

本项目仅供个人设备调试、学习与研究使用。

使用者自行承担安装、使用或修改本模块产生的一切后果，包括设备无法开机、数据丢失、OTA 失败、银行/支付应用不可用、账号风控等。

**禁止用于欺诈、绕过付费、侵犯他人权益或其他违法用途。**

## 版权

本仓库仅发布编译后的模块安装包，不提供源代码。

未经作者许可，禁止修改后发布、重新打包分发、商业使用或去除作者信息后传播。

All rights reserved.
