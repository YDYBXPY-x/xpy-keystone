# Release 发布与镜像同步

## 发布原则

- GitHub 是项目主站和主 Release 源。
- Gitee 是国内下载镜像，发布 GitHub 后同步相同安装包。
- 模块内 `update.json` 的 Gitee `zipUrl` 与 `changelog` 保持不变。
- 同一版本的 GitHub 与 Gitee Release 必须使用完全相同的 ZIP，并核对 SHA-256。

## 发布前检查

1. 确认版本号、版本说明和安装包文件名一致。
2. 确认 ZIP 可解压且为完整模块包。
3. 在本地计算 SHA-256，并与构建记录核对。
4. 检查 `update.json` 仍指向 Gitee 的更新地址。
5. 准备最终版 changelog；不要在两平台分别手写不同内容。

## 使用 GitHub Actions

仓库需配置 Gitee Actions Secret：

- `GITEE_TOKEN`：可在 `ydybxpy/xpy-keystone` 创建 Release、上传附件的 Gitee 访问令牌。

工作流使用 GitHub 自带的 `GITHUB_TOKEN` 操作 GitHub Release，不需要把 SSH 私钥放进仓库。

在 Actions 中运行 **Publish release to Gitee and GitHub**，填写：

- `version`：Release 标签，例如 `beta-v9.14`。
- `asset_url`：本次最终 ZIP 的公开 HTTPS 下载地址。
- `changelog`：同一份发布说明。

工作流会下载 ZIP、验证文件头、计算 SHA-256，先创建或更新 GitHub 主 Release，再调用脚本同步 Gitee。若同版本 GitHub ZIP 已存在，工作流会比较 SHA-256；内容不一致时停止，避免覆盖成不同包。Gitee 脚本也会检查现有附件哈希。

## 发布后核对

1. GitHub Release 存在目标版本，ZIP 和 `.sha256` 附件可下载。
2. Gitee 同版本 Release 存在相同 ZIP 与校验文件。
3. 两端 ZIP 的 SHA-256 完全相同。
4. 模块内 `update.json` 仍指向 Gitee。
5. 在国内网络环境下检查 Gitee 下载链路可访问。

如果工作流在 GitHub 成功、Gitee 失败，先查看 Gitee token 与上传日志，再重跑同一版本；脚本会检查已存在附件，避免无声同步不同内容。

## 文档站

文档由 `docs/` 中的 VitePress 页面生成。修改文档后，GitHub Pages 工作流自动构建和部署；本地可先运行：

```sh
npm ci
npm run docs:build
```

部署完成后验证站点首页和本次修改的页面路由。
