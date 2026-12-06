# 安装与更新

本页说明从哪里获取模块包、如何安装，以及模块内更新走哪条下载链路。

## 先了解平台分工

- **GitHub**：项目主站、文档和主 Release。
- **Gitee**：国内下载镜像，Release 包与 GitHub 同版本同步。
- **模块内更新**：`update.json` 的 `zipUrl` 和 `changelog` 保持 Gitee 地址，供国内设备使用。

日常设备更新优先使用 Gitee；核对主发布记录或需要查看完整版本说明时，可查看 GitHub Release。发布时应使用同一 ZIP，并比对两个平台的 SHA-256。

## 安装前检查

开始前确认：

1. 设备满足当前 Release 标注的 Android 版本与架构要求。
2. 已安装支持 Magisk 模块格式的 Root 管理器。
3. 下载的是 XPY Keystone 的完整模块 ZIP，而不是源码归档或网页压缩包。
4. 已阅读对应版本的更新说明；升级前先按[备份与恢复](./backup)指南保存需要保留的数据。
5. 设备、ROM、内核和 Root 方案存在差异，功能状态与认证结果可能不同。

## 全新安装

1. 从 [Gitee 国内下载镜像](https://gitee.com/ydybxpy/xpy-keystone/releases/latest)下载对应版本 ZIP；也可在 [GitHub Releases](https://github.com/YDYBXPY-x/xpy-keystone/releases/latest)查看主发布。
2. 在 KernelSU / Magisk 管理器中选择“从存储安装”或对应的本地模块安装入口。
3. 选中下载的 ZIP，等待安装日志结束；确认管理器报告安装完成。
4. 按管理器提示重启设备。
5. 打开模块 WebUI，完成[首次启动检查](./first-run)。

## 更新已有安装

### 管理器显示更新入口

由管理器读取模块更新清单并显示可用更新时，按管理器流程执行。模块更新清单继续从 Gitee 获取安装包。

### 管理器没有显示更新入口

1. 确认当前版本低于目标版本，并查看新版本 Release 说明。
2. 从 Gitee Releases 下载目标版本 ZIP；必要时从 GitHub 主 Release 核对版本与哈希。
3. 通过模块管理器安装本地 ZIP。
4. 安装完成后按提示重启，再检查 WebUI 中的模块版本和状态。

不要把 GitHub/Gitee 网页的“Source code”归档当作模块安装包。

## `No content provider: content://...`

这通常表示文件管理器向模块管理器传递了临时 `content://` 地址。将 ZIP 保存到设备本地存储，再从模块管理器的“从存储安装”入口直接选择该 ZIP。

## 安装后检查

- 模块管理器显示模块已安装并启用。
- 已按提示完成重启。
- WebUI 能打开，首页显示当前模块版本。
- 首次初始化完成后再判断证书或云端状态；若异常，按[首次启动检查](./first-run)逐项记录。

## 如果更新后出现异常

先记录版本、安装时间、完整报错和模块状态，再查看对应故障专题。不要通过删除 KeyMint 持久状态或清空整个模块数据来作为第一步。需要回退时，使用模块支持的备份/回滚流程，并保留当前诊断信息。
