# Sweet House · 从草稿到博客

[阅读站点](https://ryuchen.github.io/) · [文章目录](content/posts/) · [主题](themes/ryu/) · [发布仓库](https://github.com/Ryuchen/ryuchen.github.io)

这里保存文章、主题和生成网站的规则。改一篇文章，从对应的 `index.md` 开始。修改所有文章的呈现方式，再看主题与 [layouts](layouts/)。直接改线上 HTML 的内容会在下次构建时被覆盖。

## 写第一篇文章

安装 Hugo Extended 0.148.2、Python 3 和 Git。需要指定 Hugo 程序时设置 `HUGO_BIN`。在仓库根目录运行

```sh
scripts/blog new my-first-post
scripts/blog preview
```

打开 `content/posts/my-first-post/index.md`，在 TOML 头之后写 Markdown。预览服务只监听本机，包含 `draft = true` 的草稿。发布前检查标题、日期、署名、标签和封面，再把本篇改为 `draft = false`。

正文插图来自 [ImageBed](https://github.com/Ryuchen/ImageBed)。技术文章用 `develop`，生活照片用 `life`，赞助图用 `sponsor`。路径区分大小写，合并前请确认图片已在对应分支。

## 怎样验证一次改动

```sh
scripts/blog build
python3 scripts/check-release.py .blog-dist --imagebed
```

输出目录应当为空或尚未创建。检查首页、文章固定链接、RSS、站点地图与图床路径。主题改动还应在窄屏检查长代码、公式和目录。向 `main` 推送后，[构建工作流](.github/workflows/deploy.yml) 生成 `blog-preview` 供复核。

## 哪个提交会上线

| 位置 | 内容 | 用途 |
| --- | --- | --- |
| 本仓库 `develop` | 文章与主题修改 | 协作与审阅 |
| 本仓库 `main` | 已核对的源码 | 正式构建的输入 |
| `ryuchen.github.io/main` | 生成后的静态文件 | GitHub Pages 从根目录发布 |

使用桌面发布工具时，两个工作目录都要切到 `main`。手工同步时保留站点仓库的 Git 元数据、`.nojekyll`、工作流、脚本和历史资源。先检查旧链接，再提交产物。站点的手动工作流可用同一个源码 SHA 预演。

历史评论保留在 GitHub Issues。旧评论组件已经停用，历史凭据应在服务方撤销，避免将令牌写入主题或文章。
