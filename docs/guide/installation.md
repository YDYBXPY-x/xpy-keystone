# 安装与更新

## 安装前检查

- Android 12 或更高版本。
- arm64 设备。
- 已安装 KernelSU 或 Magisk 等 Root 环境及兼容的模块管理器。
- GitHub 是项目主站；Gitee 是国内下载镜像。
- 模块内更新清单继续指向 Gitee，日常更新优先使用 Gitee 下载。

设备、ROM、内核和 Root 方案存在差异，部分能力可能因系统实现不同而不可用。

## 安装

1. 日常更新从 [Gitee 国内下载镜像](https://gitee.com/ydybxpy/xpy-keystone/releases) 获取；需要查看主发布记录时打开 [GitHub Releases](https://github.com/YDYBXPY-x/xpy-keystone/releases)。
2. 下载对应版本的 `XPY-Keystone-*.zip`。
3. 在 KernelSU / Magisk 模块管理器中选择本地安装包并安装。
4. 按管理器提示重启设备。
5. 打开模块 WebUI，等待首次初始化完成，再查看首页状态。

## 升级

更新由模块管理器的模块更新功能或手动安装 Release ZIP 完成。若管理器没有显示更新入口，可从 Releases 下载较新的 ZIP 手动安装。升级前建议使用模块内的备份功能保存当前配置。

## 安装器提示 `No content provider`

这通常是文件选择器传递了 `content://` 地址。将 ZIP 放到设备本地存储，再从模块管理器选择“从存储安装”并直接选取该 ZIP。
