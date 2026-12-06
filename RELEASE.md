# Release 发布说明

GitHub 是 XPY Keystone 的主力站，Gitee 是国内下载镜像。GitHub Actions 的 `Publish release to Gitee and GitHub` 工作流按“GitHub 主发布 → Gitee 同步镜像”的顺序，把同一个 ZIP 发布到两个平台。模块内 `update.json` 保持指向 Gitee，不切换下载入口。

## 使用条件

在 GitHub 仓库的 Actions secrets 中添加：

- `GITEE_TOKEN`：有权创建 Release 和上传附件的 Gitee 令牌。

工作流使用 GitHub 自带的 `GITHUB_TOKEN` 发布 GitHub Release，不需要把 GitHub 私钥写入仓库。

## 发布参数

手动运行工作流时填写：

- `version`：例如 `beta-v9.14`。
- `asset_url`：本次确切 ZIP 的 HTTPS 地址。
- `changelog`：发布说明。

工作流会下载同一个 ZIP，计算 SHA-256，生成 `.sha256` 附件，再上传至 GitHub 和 Gitee。Gitee 上传脚本不会把令牌写入日志或发布说明。

## Pages

启用仓库 Settings → Pages → Source: GitHub Actions。推送 `docs/` 或文档构建配置后，Pages 工作流会自动构建并部署。
