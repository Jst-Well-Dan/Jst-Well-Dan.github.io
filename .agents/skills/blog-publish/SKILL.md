---
name: blog-publish
description: 一键发布 Markdown 文章到 Hugo 博客。自动补全 front matter（title/date/description/tags/categories/cover）、整理文件到 Page Bundle、修正图片语法、git commit & push 触发部署。触发词：发布博客、发布文章、blog-publish、/blog-publish、上传文章到博客、把这篇文章发布到博客。
---

# Blog Publish 工作流

## 博客项目信息

- **项目根目录**：`E:\Python_Doc\My_Github\Dan's blog`
- **文章目录**：`content/posts/YYYY-MM-DD-<slug>/`（日期前缀按 front matter 的 `date`）
- **源稿目录**：`Draft/`（已 gitignore，不要提交）
- **部署地址**：`https://Jst-Well-Dan.github.io/`
- **categories 三选一**：`AI与学习` / `金融与投资` / `工具与技术`

## 执行步骤

### Step 1：获取源文件路径

- 若用户在调用时提供了文件路径参数，直接使用
- 否则用 AskUserQuestion 请用户提供源 Markdown 文件的**绝对路径**

### Step 2：读取文件 & 扫描图片

```
Read 工具读取源 Markdown 文件全文
Glob 工具扫描同目录下的图片：*.{png,jpg,jpeg,webp,gif}
```

记录：文件内容、图片文件列表（含完整路径）、哪一张是封面图、哪些是正文插图。

### Step 3：分析 & 补全 front matter

检查文件是否已有 `---` front matter 块。

**需要确保以下字段完整：**

| 字段 | 规则 |
|------|------|
| `title` | 从 front matter 或第一个 H1 标题提取 |
| `date` | 若无则用今天日期（YYYY-MM-DD 格式） |
| `description` | LLM 生成一句话摘要，≤50字，中文 |
| `categories` | 根据内容判断，三选一（见上方） |
| `tags` | 3-5 个关键词，中文或英文 |
| `cover` | **必须写成对象格式**，且封面图文件位于本 Page Bundle 内（见下方说明） |
| `draft` | 不加此字段（发布文章不需要） |

**`cover` 字段格式规范（重要，历史最易出错）：**

```yaml
# ✅ 正确（对象格式）
cover:
  image: "cover-xxx.png"

# ❌ 错误（字符串格式）
cover: cover-xxx.png
```

- 封面只通过 front matter 的 `cover.image` 设置；值只写同目录文件名，不带路径。
- **不要在正文中重复写封面引用**（例如正文第一行再放一次 `![](cover-xxx.png)`）；如果源稿有，把信息移到 `cover.image` 后删掉正文那一行。
- 正文里的解释性插图仍留在正文，不要误当封面。
- 若文章没有任何封面图，先向用户确认封面，不要随意拿正文图充当封面。
- **已有字段保留原值**，但 cover 缺失、写成字符串或正文重复封面时必须修正。

向用户展示完整 front matter 预览，请用户确认（或修改后继续）。

### Step 4：确定目录名

- 目录名格式为 `YYYY-MM-DD-<slug>`
- 日期前缀使用 front matter 中的 `date`（补全后）
- `<slug>` 优先使用源文件名（不含扩展名），空格替换为 `-`，转为小写，去除特殊字符
- 展示给用户确认

### Step 5：创建 Page Bundle

目标目录：`E:\Python_Doc\My_Github\Dan's blog\content\posts\YYYY-MM-DD-<slug>\`

```bash
# 创建目录（若不存在）
mkdir -p "E:/Python_Doc/My_Github/Dan's blog/content/posts/YYYY-MM-DD-<slug>"

# 复制图片文件（封面和正文图都要）
cp "/source/path/image.png" "E:/Python_Doc/My_Github/Dan's blog/content/posts/YYYY-MM-DD-<slug>/image.png"
```

用 Write 工具写入 `index.md`，内容为：
- 完整 front matter（Step 3 确认后的版本）
- 文章正文（已修正图片语法，见 Step 6）

### Step 6：修正图片语法

写入 index.md 前，对正文进行以下替换：

- Obsidian 语法 `![[image.png]]` → `![](image.png)`
- 绝对路径引用 `![](C:/xxx/image.png)` → `![](image.png)`（仅保留文件名）
- 确保所有图片引用均为**相对路径**（即只有文件名，无路径前缀）
- 删除正文中重复的封面图引用（封面由 front matter `cover.image` 负责）

### Step 7：Git 发布

在博客根目录执行：

```bash
cd "E:/Python_Doc/My_Github/Dan's blog"
git add "content/posts/YYYY-MM-DD-<slug>/"
git commit -m "feat: publish <title>"
git push origin main
```

完成后告知用户：
- commit hash
- GitHub Actions 将在约 1 分钟内自动构建部署
- 预览地址：`https://Jst-Well-Dan.github.io/posts/YYYY-MM-DD-<slug>/`

## 验证清单

执行完成后自动验证：
- [ ] `content/posts/YYYY-MM-DD-<slug>/index.md` 存在且 front matter 完整
- [ ] 目录日期前缀与 front matter 的 `date` 一致
- [ ] `cover` 字段为对象格式（`cover:\n  image: xxx`），而非字符串
- [ ] `cover.image` 指向的文件确实存在于同目录
- [ ] 正文里没有重复的封面图引用
- [ ] 所有正文图片引用均为相对路径且文件已复制到同目录
- [ ] `hugo --gc --minify` 构建通过
- [ ] `git status` 确认没有误加 `Draft/`、`public/`、`.env` 等忽略文件
- [ ] `git log --oneline -1` 确认 commit 成功

## 常见问题

**Q：slug 含中文怎么处理？**
保留中文（Hugo 支持中文 slug），或询问用户是否需要拼音化。

**Q：文章已存在同名 slug？**
发现冲突时提示用户选择：覆盖 / 新建不同 slug / 取消。

**Q：图片路径不确定？**
如果正文中的图片引用路径与实际扫描到的文件名不匹配，列出差异请用户确认。

**Q：已有文章需要改造封面？**
将正文顶部重复的封面图移入 front matter `cover.image`，删除正文那一行，并确认文件在同目录。
