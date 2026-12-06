# 常见问题

## 首页字段暂时为空

首次初始化尚未完成时，部分字段可能暂时为空。等待初始化状态更新后重新查看。

## 模块管理器没有更新按钮

检查当前模块版本是否低于 Release 最新版本，并确认模块管理器支持原生模块更新。也可以从 [GitHub Releases](https://github.com/YDYBXPY-x/xpy-keystone/releases) 或 [Gitee Releases](https://gitee.com/ydybxpy/xpy-keystone/releases) 手动安装 ZIP。

## 云端显示未连接

检查设备网络和模块版本，返回 WebUI 刷新状态。持续异常时导出诊断信息并反馈。

## 安装提示 `No content provider`

先将 ZIP 放到设备存储，然后通过模块管理器的本地文件安装入口选择 ZIP。

## 能保证认证结果通过吗

不能保证。结果受设备、ROM、证书、配置及服务端策略影响。

## 完整性测试显示未通过，或出现 `Unknown Attestation Key`

这两类结果含义不同：完整性评估未通过不等于 KeyMint 密钥生成失败；`Unknown Attestation Key` 也可能是检测工具兼容性提示。请按[认证、KeyMint 与 SOTER 排查流程](/troubleshooting/integrity-and-soter)逐项检查，避免一次性清除数据或重置密钥状态。

## 应用报 SOTER 服务异常

先检查该应用的作用域、SOTER 身份绑定和本地随机身份设置。作用域与身份绑定是分开的配置；按专题流程一次调整一项并复测：[认证、KeyMint 与 SOTER 排查流程](/troubleshooting/integrity-and-soter)。

## 在哪里反馈问题

先阅读[故障排查索引](/troubleshooting/)，再提交到 [GitHub Issues](https://github.com/YDYBXPY-x/xpy-keystone/issues) 或 [Gitee Issues](https://gitee.com/ydybxpy/xpy-keystone/issues)。反馈前请移除私钥、账号和设备序列号。
