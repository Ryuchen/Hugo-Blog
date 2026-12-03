# Sweet House · Hugo 发布手册

- 源码和文章：`Ryuchen/Hugo-Blog`。
- 图床：`Ryuchen/ImageBed`，存量链接继续用 `develop`（技术文配图）、`life`（生活图片）、`sponsor`（赞助资料）；新文章应上传到对应分支，先核文件和链接，不在这里保存图床令牌。
- 正式站点：<https://ryuchen.github.io/>。GitHub Pages 仓发布静态产物。源码仓只构建和验收，不再自动写 Pages 或通过 SSH 同步腾讯云。

## 写作和预览

安装 Hugo Extended 0.148.2、Python 3 后，在源码仓执行：

```bash
scripts/blog new my-first-post
scripts/blog preview
```

新文章在 `content/posts/my-first-post/index.md`，默认 `draft = true`。写作端（包括禅知）使用 Markdown 文件作为交接口：将导出的正文粘到新草稿的 TOML 头之后，检查标题、日期、署名、标签，再把正文配图指到已存在的 ImageBed 文件。预览地址由 Hugo 显示，只绑定本机。校对后改为 `draft = false` 再提交。未配置禅知实例/API，也不假设它有自动同步接口。

图床示例：

```markdown
![配图说明](https://cdn.jsdelivr.net/gh/Ryuchen/ImageBed@develop/YYYY/MM/DD/example.webp)
```

## 验收和发布

```bash
scripts/blog build
python3 scripts/check-release.py .blog-dist --imagebed
```

构建目标必须为空，避免把历史产物顺带发布。发布前检查首页、文章入口、RSS、站点地图、主题资源和图床；在 GitHub 下载 `blog-preview` 看构建产物。

合并源码后，到 `Ryuchen/ryuchen.github.io` 的 **Actions → Publish Hugo blog**。先预演，再使用同一个已验收的源码 SHA 发布。发布使用该仓库的短效权限，不使用跨仓库 SSH 密钥。首次正式发布前，需要将该仓库 **Settings → Pages → Source** 设为 **GitHub Actions**。没有确认切换前，旧站继续从 `master` 根目录发布。

旧 Gitalk 和 Gitment 已停用，历史评论仍留在 GitHub Issues。原先出现在历史源码和静态 HTML 的旧 OAuth 密钥需要到 GitHub 撤销；不要把新密钥放回网页。
