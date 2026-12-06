# 常见问题

这里提供简短答复。需要按步骤排查时，进入对应专题；提交问题前请先阅读[故障排查索引](../troubleshooting/)。

## 模块安装或升级从哪里下载？

模块内更新和国内手动下载使用 [Gitee 国内镜像](https://gitee.com/ydybxpy/xpy-keystone/releases)。GitHub 是项目主站与主 Release。两个平台应发布同一版本、同一 ZIP；模块内 `update.json` 保持 Gitee 地址。

完整步骤见[安装与更新](../guide/installation)。

## 首页字段暂时为空怎么办？

首次初始化或后台同步尚未结束时，字段可能暂时为空。等待状态结束后再刷新。持续为空时记录模块版本、字段名称和状态页截图，参照[首次启动检查](../guide/first-run)。

## 云端显示未连接怎么办？

先确认设备网络，再检查模块已启用并完成重启，然后记录 WebUI 的完整状态文字。模块更新下载链路（Gitee）与 WebUI 云端连接不是同一个问题，应分别描述。详见[首次启动与连接状态](../guide/first-run)。

## 证书同步失败怎么办？

不要连续重复同步或手工覆盖活动文件。记录同步时间、错误文本和当前证书状态，检查网络并导出脱敏诊断；之后参照[证书与 Keybox](../guide/keybox)。

## 安装时报 `No content provider: content://...`

将 ZIP 保存到设备本地存储，再从 KernelSU / Magisk 管理器的“从存储安装”入口直接选择 ZIP。不要通过“分享/打开方式”传递临时 `content://` 地址。

## 完整性检测未通过，是否表示 KeyMint 故障？

不一定。完整性判定、KeyMint 密钥生成、TEE 服务状态和 SOTER 是不同层次。先记录具体测试项和影响范围，再按[认证、KeyMint 与 SOTER 排查](../troubleshooting/integrity-and-soter)分支处理。

## `Unknown Attestation Key` 是什么？

它说明当前检测工具未识别该 Attestation Key；也可能与检测工具版本或识别路径有关。若模块诊断中的 KeyMint/Keystore2 状态正常，不能只凭这条工具输出判断系统密钥服务失效。查看[认证故障排查](../troubleshooting/integrity-and-soter)。

## 某个应用报 SOTER 服务异常怎么办？

先确认应用作用域，再单独检查 SOTER 身份绑定和本地身份设置；一次只调整一项，重启目标应用并复测。参照[应用作用域](../guide/app-scope)与[SOTER 排查流程](../troubleshooting/integrity-and-soter)。

## Play Integrity 或其他认证结果可以保证通过吗？

不能保证。结果可能受设备、ROM、证书状态、应用版本、配置和服务端策略影响。文档描述的是排查方法，不是结果承诺。

## 备份能发给别人帮忙看吗？

不要发送完整备份。Keybox 和完整密钥状态备份可能含私钥或敏感配置。只分享脱敏后的状态、错误文本与必要日志，详见[备份与恢复](../guide/backup)。

## 问题在哪里反馈？

优先在 [GitHub Issues](https://github.com/YDYBXPY-x/xpy-keystone/issues) 反馈；GitHub 访问不便时可使用 [Gitee Issues](https://gitee.com/ydybxpy/xpy-keystone/issues)。反馈格式见[故障排查索引](../troubleshooting/)。
