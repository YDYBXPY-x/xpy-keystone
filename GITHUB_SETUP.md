# GitHub 项目设置与平台分工

## 仓库职责

- GitHub 仓库 `YDYBXPY-x/xpy-keystone`：项目主站、主分支、文档源、GitHub Pages、Issues 和主 Release。
- Gitee 仓库 `ydybxpy/xpy-keystone`：GitHub 内容镜像、国内下载 Release 和模块内更新链路。
- 更新策略：模块内 `update.json` 保持 Gitee `zipUrl` 与 `changelog`。日常设备更新优先使用 Gitee。

## 首次设置

1. GitHub 仓库默认分支使用 `master`。
2. 在 Settings → Pages → Build and deployment 中将 Source 设为 **GitHub Actions**。
3. 在 Settings → Secrets and variables → Actions 中设置 `GITEE_TOKEN`。
4. 在 Actions → General 中允许工作流写入 Release 所需内容，并遵循工作流声明的最小 `contents: write` 权限。
5. 运行 `Deploy documentation to GitHub Pages`，确认首页及专题页面可访问。

## 日常同步

1. 先在 GitHub 主站提交文档或项目主页变更。
2. 确认 GitHub Actions 构建通过。
3. 将同一提交同步到 Gitee 镜像。
4. 新版本发布时先发 GitHub Release，再同步相同 ZIP、说明和 SHA-256 到 Gitee。
5. 每次同步后比较两边目标分支提交和 Release 附件哈希。

## 变更注意事项

- 保持 `update.json` 的 Gitee 地址不变，除非维护者另行明确决定调整。
- 不把 `node_modules/`、VitePress 构建输出或 SSH 私钥提交到仓库。
- 不在 README、Issue、Release 说明或 workflow 日志里写入访问令牌。
- Issue 优先在 GitHub 管理；Gitee 保留国内访问备用入口。
