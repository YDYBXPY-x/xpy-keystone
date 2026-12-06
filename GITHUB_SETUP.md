# GitHub 设置清单

1. 创建仓库 `YDYBXPY-x/xpy-keystone`。
2. 将仓库默认分支设为 `master`，推送 Gitee 镜像内容。
3. 在 Settings → Pages 中选择 GitHub Actions。
4. 在 Settings → Secrets and variables → Actions 中添加 `GITEE_TOKEN`。
5. 在 Settings → Actions → General 中允许工作流使用 `Read and write permissions`，或保留工作流中的 `contents: write` 权限并按页面提示授权。
6. 推送文档后确认 Pages 地址为 `https://ydybxpy-x.github.io/xpy-keystone/`。
7. 运行 Release 工作流，确认 GitHub 主 Release 先成功，再确认 Gitee 镜像中的 ZIP 和 `.sha256` 与 GitHub 完全一致。
8. 不修改模块内 `update.json` 的 Gitee `zipUrl` 和 `changelog` 地址；国内设备更新继续走 Gitee。
