---
name: blog-publish
description: 从 Obsidian 创作原稿选择性发布 Markdown 文章到 Hugo 博客。自动转换 front matter（title/date/description/categories/tags/cover）、过滤私密块与内部双链、复制公开图片到 Page Bundle、git commit & push 触发部署。触发词：发布博客、发布文章、blog-publish、/blog-publish、上传文章到博客、把这篇文章发布到博客。
---

# Blog Publish 工作流（Obsidian → Hugo）

## 路径与原则

- **博客项目根目录**：`E:\Python_Doc\My_Github\Dan's blog`
- **博客文章输出目录**：`content/posts/YYYY-MM-DD-<slug>/`
- **Obsidian vault**：`E:\OneDrive\Dan's NoteBook with Obsidian\Dan's Knowledge Base`
- **Obsidian 创作原稿目录**：`<vault>/70_创作/YYYY/YYYY-MM-DD 标题/`
- **唯一事实来源**：Obsidian `70_创作/` 中的创作原稿；博客 `content/posts/` 只是选择性发布产物。
- **categories 三选一**：`AI与学习` / `金融与投资` / `工具与技术`
- **不纳入本流程**：`Writing/2_宏观内参`、`Writing/1_蹊涯写作`、金融 vault；`Draft/` 不再是默认源稿目录。
- **默认不修改原稿**：发布只做读取和格式转换，不修改 Obsidian 中的正文、front matter 或图片；也不直接手改已发布博客正文后再回写源稿。

## 执行步骤

### Step 1：定位 Obsidian 源稿

- 若用户提供了文章路径或标题，在 `<vault>/70_创作/` 下定位对应的 Markdown 文件（只匹配文章目录根部主稿，忽略 `_版本/`、`_参考/`）。
- 若用户给的是文件夹，取该文件夹根部唯一的文章 Markdown 文件（排除 `创作索引.md`）；根部有多个候选时让用户选择。
- 找到多个候选时，用 AskUserQuestion 让用户选择；找不到时停止并询问。
- 如果用户给的源文件不在 `70_创作/`，先确认是否要迁入 `70_创作/`，不要直接发布仓库里的旧草稿。

读取源 Markdown 全文，并记录：原稿绝对路径、文章所在目录、目录内图片文件、H1 标题、front matter。

### Step 2：读取并校验创作原稿

**原稿 front matter 预期字段：**

| 字段 | 规则 |
|------|------|
| `type` | 应为 `writing`；缺失或不是 `writing` 时提示确认 |
| `created` | 必填，`YYYY-MM-DD`，不加引号 |
| `description` | 必填，一句话摘要（建议 ≤60 字）；缺失时生成后请用户确认 |
| `cover` | 可选字符串，如 `attachments/cover-xxx.png`（也兼容只写文件名）；发布时必须有封面图 |

**标题与校验：**

- 文章标题取正文第一个 H1 `# ...`，删除 H1 后剩余内容作为正文；不要把 H1 再重复写进博客正文。
- 找不到 H1 时停止并询问标题。
- 不读取/沿用原稿中可能遗留的 `title`、`categories`、`tags`、`slug` 等博客发布字段；发布字段在 Step 4 生成并确认。
- 检查正文中的 `<!-- blog:private:start -->` 与 `<!-- blog:private:end -->` 是否成对、闭合、无嵌套。

### Step 3：生成公开正文与图片清单

按以下顺序处理正文（只修改导出副本，不改源稿）：

1. **删除私密块**：移除所有 `<!-- blog:private:start -->` 与 `<!-- blog:private:end -->` 之间的内容，只保留公开正文。
2. **自动删除内部双链**：删除公开正文中所有 Obsidian 内部双链 `[[...]]`、`[[...|...]]` 的标记及文字。图片嵌入 `![[xxx.png]]` 属于图片引用，不按内部双链删除，下一步转为图片语法。
3. **转换图片**：
   - `![[attachments/file.png]]` / `![[file.png]]` / `![[file.png|300]]` → 只取文件名，转成 Markdown 图片 `![](file.png)`；`|` 后若是文字说明可作 alt。
   - 普通 Markdown 图片 `![alt](file.png)` 或 `![alt](attachments/file.png)` 同样只保留相对文件名。
   - 图片引用只使用相对文件名，不带 `attachments/` 或任何路径前缀。
   - 若使用绝对路径（如 `C:\...\image.png`），只提取文件名，并在文章目录和 `<vault>/attachments/` 中查找同名文件；找不到则停止并报告缺失文件。
4. **解析图片文件**：按文章目录优先、`<vault>/attachments/` 次之的顺序查找所有正文图片和封面文件；找不到时列出差异并请用户确认，不要猜测。
5. **只收集公开正文实际引用的图片 + 封面**；私密块中的图片不复制到博客 Page Bundle。

正文中如果仍有无法处理的 Obsidian 语法（例如非图片嵌入 `![[笔记]]`、未闭合私密块），停止并报告具体位置。

### Step 4：补全发布元数据并确认

先生成发布字段预览，**用户确认后再写文件**：

- `title`：来自 H1。
- `date`：默认取 `created`；用户显式指定发布日期时使用用户值。
- `slug`：从 H1 提炼简短 slug（保留中文/英文/数字，去除问号等标点，空格转 `-`），默认目录名为 `YYYY-MM-DD-<slug>`（日期取 `date`）。展示给用户可修改。
- `description`：沿用 Obsidian 原稿；缺失时生成一句话摘要。
- `categories`：根据内容判断，三选一（`AI与学习` / `金融与投资` / `工具与技术`），请用户确认。
- `tags`：3–5 个关键词，中文或英文，请用户确认。
- `cover`：Obsidian 字符串 `cover: attachments/xxx.png`（或 `cover: xxx.png`）转为博客对象格式，并把封面文件从文章目录或 `<vault>/attachments/` 复制到 Page Bundle：
  ```yaml
  cover:
    image: "xxx.png"
  ```
  封面文件缺失时暂停，提示先用 `dans-cover` 补封面或由用户明确确认；不要静默省略。

**目标目录冲突处理**：若 `content/posts/YYYY-MM-DD-<slug>/` 已存在，询问用户是更新现有文章（复用目录和 URL）还是换新 slug；更新时不要无提示覆盖无关文件。

### Step 5：写入 Page Bundle

目标目录：`E:\Python_Doc\My_Github\Dan's blog\content\posts\YYYY-MM-DD-<slug>\`

```bash
mkdir -p "E:/Python_Doc/My_Github/Dan's blog/content/posts/YYYY-MM-DD-<slug>"
```

- 复制封面文件和公开正文引用的图片到目标目录，保持文件名一致。
- 用 Write/Edit 工具写入 `index.md`：完整博客 front matter + 已移除 H1 的公开正文。
- 博客正文使用相对图片引用 `![alt](filename.png)`，不要包含 `![[...]]`、`[[...]]` 或 `<!-- blog:private... -->`。
- 不修改 Obsidian 源稿，不把 `内容` 写回 vault。

### Step 6：验证

在博客根目录执行并检查：

```bash
cd "E:/Python_Doc/My_Github/Dan's blog"
hugo --gc --minify
```

验证清单：
- [ ] `content/posts/YYYY-MM-DD-<slug>/index.md` 存在，front matter 完整
- [ ] `title` 来自 H1，`date` 与目录日期一致，`description` 完整
- [ ] `categories` 为三选一，`tags` 为 3–5 个
- [ ] `cover` 为对象格式，且 `cover.image` 指向的封面文件存在于同目录
- [ ] 所有正文图片引用为相对路径，且引用的文件已复制到同目录
- [ ] 输出正文中无私密块残留、无 `[[...]]` 内部双链、无 `![[...]]`
- [ ] 构建通过
- [ ] `git status` 只包含本次文章变更（`public/` 等忽略文件不入库）

### Step 7：Git 发布

```bash
cd "E:/Python_Doc/My_Github/Dan's blog"
git add "content/posts/YYYY-MM-DD-<slug>/"
git commit -m "feat: publish <title>"
git push origin main
```

更新已有文章时使用 `feat: update <title>`。完成后告知用户：commit hash、GitHub Actions 约 1 分钟内自动部署、预览地址 `https://Jst-Well-Dan.github.io/posts/YYYY-MM-DD-<slug>/`。

## 常见问题

**Q：Obsidian 正文里有内部双链怎么办？**
公开正文中的 `[[...]]` 由本 skill 自动删除；如果这句不能失去内容，请把整段移入 `<!-- blog:private:start -->` 私密块，或发布前改成普通正文。

**Q：原稿含多个稿本或 slug 冲突？**
只发布用户明确指定的 Markdown 文件；多个候选或目标目录冲突时先询问，不自行猜。

**Q：Obsidian 图片在 `attachments/` 里？**
可以引用，但发布时只把公开正文实际用到的图片复制到博客 Page Bundle；图片文件名若冲突先询问。
