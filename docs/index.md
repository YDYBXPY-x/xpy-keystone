# XPY Keystone 使用手册

欢迎使用 XPY Keystone。本站按“准备与安装 → 首次启动 → 日常管理 → 排障与反馈”组织。第一次使用建议按顺序阅读；遇到明确错误时，直接进入对应排障专题。

> **平台分工**：GitHub 是项目主站；Gitee 是国内下载镜像；模块内更新继续从 Gitee 获取。两边 Release 应为同版本、同一 ZIP，并核对 SHA-256。

## 先选你现在要做的事

| 我想…… | 从这里开始 | 接下来 |
| --- | --- | --- |
| 了解项目、下载渠道和反馈方式 | [关于项目与反馈](./about) | 根据需要进入安装或排障章节 |
| 安装、升级模块 | [安装与更新](./guide/installation) | [首次启动检查](./guide/first-run) |
| 第一次打开 WebUI | [首次启动检查](./guide/first-run) | 按需查看证书、应用或备份指南 |
| 查看或同步证书 | [证书与 Keybox](./guide/keybox) | 出错时看[认证故障排查](./troubleshooting/integrity-and-soter) |
| 只对某个应用调整设置 | [应用作用域](./guide/app-scope) | 一次调整一项并复测 |
| 保存配置或恢复状态 | [备份与恢复](./guide/backup) | 先确认备份来源和恢复范围 |
| 完整性测试未通过 | [认证、KeyMint 与 SOTER 排查](./troubleshooting/integrity-and-soter) | 按分支检查，不要混为一种错误 |
| 不知道错误属于哪类 | [故障排查索引](./troubleshooting/) | 收集环境、错误与复现信息 |
| 找简短答案 | [常见问题](./faq/) | 仍未解决再提交反馈 |

## 推荐阅读顺序

### 第一次使用

1. [安装与更新](./guide/installation)：确认下载渠道、安装 ZIP 与重启流程。
2. [首次启动与连接状态](./guide/first-run)：等待初始化结束，辨别下载链路与云端接口状态。
3. [证书与 Keybox](./guide/keybox)：先查看现状，再决定是否同步或回滚。
4. [应用作用域与身份绑定](./guide/app-scope)：仅为目标应用配置，逐项复测。
5. [备份与恢复](./guide/backup)：记录备份范围并保护私钥材料。

### 遇到问题

先读[故障排查总流程](./troubleshooting/)判断影响范围，再跳转到具体专题；短问题可先查[常见问题](./faq/)。

| 问题类别 | 常见表现 | 推荐页面 |
| --- | --- | --- |
| 下载/安装/更新 | 下载中断、校验不一致、安装失败、版本未变、更新按钮缺失 | [安装与更新](./guide/installation) |
| 初始化/WebUI | 首页空白、初始化停滞、云端未连接、服务状态异常 | [首次启动与连接状态](./guide/first-run) |
| 证书/同步 | 证书过期、同步超时、状态未变化、解析/匹配错误 | [证书与 Keybox](./guide/keybox) |
| 单个应用 | 找不到应用、作用域未生效、身份绑定异常、多用户实例混淆 | [应用作用域](./guide/app-scope) |
| 完整性/KeyMint/SOTER | 测试失败、Unknown Attestation Key、SOTER 报错、应用来源提示 | [认证专项排查](./troubleshooting/integrity-and-soter) |
| 恢复/更新后异常 | 备份失败、恢复后状态变化、需要回滚 | [备份与恢复](./guide/backup) + [总排障流程](./troubleshooting/) |
| 不知道问题在哪层 | 单应用、系统服务或网络问题难区分 | [故障排查总流程](./troubleshooting/) |
| 准备截图、日志或诊断包 | 提交前整理材料并脱敏 | [诊断与反馈材料准备](./diagnostics) |

## 处理问题的统一方法

**先观察，再判断；先小范围变更，再复测；最后整理证据。**

1. 记录设备环境、模块版本、完整报错和发生时间。
2. 查看 WebUI 状态、证书有效期和相关服务状态。
3. 判断影响范围：一个应用还是多个应用；单项检测还是模块诊断也异常。
4. 一次只做一项可回滚的改动，并在每一步后复测。
5. 无法定位时保留现状和备份，导出脱敏诊断后反馈。

不因单条检测结果清除 KeyMint 持久状态，不把 Keybox、私钥或完整密钥备份发到公开位置。

## 项目入口

- [GitHub 项目主站、Release 与 Issues](https://github.com/YDYBXPY-x/xpy-keystone)
- [GitHub Releases（主发布）](https://github.com/YDYBXPY-x/xpy-keystone/releases)
- [Gitee Releases（国内下载镜像）](https://gitee.com/ydybxpy/xpy-keystone/releases)
- [GitHub Issues（优先反馈）](https://github.com/YDYBXPY-x/xpy-keystone/issues)
- [Gitee Issues（备用反馈入口）](https://gitee.com/ydybxpy/xpy-keystone/issues)

> 模块内更新清单 `update.json` 保持指向 Gitee，日常设备更新优先使用 Gitee 下载。

## 版本与适用范围

本站说明通用操作逻辑，界面字段会随模块版本变化。涉及具体按钮名称时，以设备当前 WebUI 为准；涉及版本差异时，优先查看对应 GitHub Release 说明。模块运行结果还受设备、ROM、Root 方案、证书和服务端判定影响，文档不承诺某项检测结果。

反馈前请移除账号、访问令牌、Keybox 私钥、设备序列号和其他个人信息。
