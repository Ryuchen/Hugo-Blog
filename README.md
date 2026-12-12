# Sweet House · Hugo 发布手册

[博客源码](https://github.com/Ryuchen/Hugo-Blog) 管理文章、主题和构建检查。[站点仓库](https://github.com/Ryuchen/ryuchen.github.io) 管理对外发布的静态文件。正式地址为 <https://ryuchen.github.io/>。

## 撰写与预览

准备 Hugo Extended 0.148.2 和 Python 3。可通过 `HUGO_BIN` 指定 Hugo 程序路径。在源码仓库根目录执行以下命令。

```bash
scripts/blog new my-first-post
scripts/blog preview
```

新文章位于 `content/posts/my-first-post/index.md`，初始状态为 `draft = true`。将 Markdown 正文放在 TOML 头之后，检查标题、日期、署名、标签和配图。本地预览包含草稿，仅监听回环地址。校对完成后再将草稿标志改为 `false`。

[ImageBed](https://github.com/Ryuchen/ImageBed) 用 `develop` 保存技术配图，`life` 保存生活照片，`sponsor` 保存赞助图片。提交文章前请核对分支、路径和大小写。

```markdown
![配图说明](https://cdn.jsdelivr.net/gh/Ryuchen/ImageBed@develop/YYYY/MM/DD/example.webp)
```

## 构建和验收

指定一个不存在或为空的输出目录，避免把历史文件混入新站点。

```bash
scripts/blog build
python3 scripts/check-release.py .blog-dist --imagebed
```

检查首页、文章入口、RSS、站点地图、主题样式和图片链接。推送到本仓库的 `master` 后，GitHub Actions 会构建并检查站点，产物名为 `blog-preview`。此工作流不写入发布仓库，也不连接云主机。

## 发布到 GitHub Pages

当前 GitHub Pages 从 `Ryuchen/ryuchen.github.io` 的 `master` 根目录发布。将验收通过的静态产物同步到该仓库时，保留 `.nojekyll`、工作流、维护脚本和仍有引用的历史资源。检查变更清单后提交到该仓库的 `master`，并确认线上内容已更新。不同仓库的 `.git` 目录应保持独立。

站点仓库的 `Publish Hugo blog` 工作流支持手动预演，输入已审核的源码 `master` 提交号。只有在明确将 Pages 来源切换到 GitHub Actions 后，才使用该工作流的正式发布选项。

旧版评论组件已停用，历史评论仍在 GitHub Issues。旧源码和构建产物中的 OAuth 凭据需要在提供方撤销。请勿把密钥放在页面、文章或仓库配置中。
