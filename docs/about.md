# 关于项目与反馈

## XPY Keystone 是什么

XPY Keystone 是 Android Root 环境下的 KeyMint / Keybox 管理与设备认证辅助模块。项目主要发布编译后的模块包、用户文档、版本说明和问题反馈入口。具体能力以设备当前安装版本的 WebUI 和 Release 说明为准。

## 功能模块概览

- **证书与 Keybox**：查看当前状态，并使用 WebUI 当前版本支持的同步、切换、回滚或有效性检查。
- **系统状态**：查看 KeyMint、Keystore2、TEE / StrongBox、RKP 等相关状态和诊断。
- **应用配置**：管理应用作用域、SOTER 身份及按应用配置。
- **系统维护**：查看模块状态、云端连接状态并导出诊断信息。

页面字段和可用操作会随模块版本及设备实现变化；操作前请记录原状态，操作后按同一测试复测。

## 平台职责

| 平台 | 主要职责 |
| --- | --- |
| [GitHub 项目主站](https://github.com/YDYBXPY-x/xpy-keystone) | 项目主页、文档源、Issue、Actions 与主 Release |
| [GitHub Pages](https://ydybxpy-x.github.io/xpy-keystone/) | 在线用户手册 |
| [Gitee 仓库](https://gitee.com/ydybxpy/xpy-keystone) | 国内镜像与备用反馈入口 |
| Gitee Release | 国内手动下载与模块内更新；`update.json` 继续指向 Gitee |

同版本双端 Release 应使用同一 ZIP，并核对 SHA-256。若主站与镜像版本标记不一致，以 GitHub 主 Release 为主记录，同时等待镜像完成同步。

## 提交问题前

1. 按[故障排查总流程](./troubleshooting/)记录环境、错误、影响范围和已尝试步骤。
2. 搜索已有 Issue，判断是否已有相同问题。
3. 确认反馈描述的是模块包下载、WebUI 云端连接、证书同步、单应用行为，还是系统服务状态。
4. 导出诊断后检查附件，确保没有敏感材料。

优先提交 [GitHub Issues](https://github.com/YDYBXPY-x/xpy-keystone/issues)；GitHub 访问不便时使用 [Gitee Issues](https://gitee.com/ydybxpy/xpy-keystone/issues)。

## 反馈信息清单

- 模块版本、Root 管理器及版本。
- 设备型号、Android 版本、ROM。
- 相关应用名称、版本和安装来源（仅在与问题相关时）。
- 完整错误、发生时间、影响范围和最后一次正常时间。
- 可复现步骤、预期/实际结果、每项已尝试操作和结果。
- 脱敏后的 WebUI 状态截图或诊断材料。

## 隐私与数据

Keybox、私钥和完整密钥状态备份属于敏感材料。不要上传到公开仓库、Issue、群聊或公开网盘。公开反馈前移除账号、令牌、设备序列号和其他可识别个人信息。

## 文档适用范围

本站用于说明通用流程，不承诺特定设备或第三方应用的认证判定。按钮名称、字段和流程以当前 WebUI 为准；版本差异以对应 GitHub Release 说明为准。
