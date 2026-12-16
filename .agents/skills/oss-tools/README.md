# OSS Tools

一个用于上传文件到云存储和管理 Markdown 图片资源的 Claude Code 技能。

## 这个技能能做什么？

OSS Tools 提供两大核心功能：

1. **上传文件** - 上传任意文件（图片、PDF、视频等）到 OSS 并获取可分享的 URL
2. **处理 Markdown 图片** - 自动上传 Markdown 文件中的本地图片并替换为云端 URL

适用于发布文档、分享文件或将本地资源迁移到云存储。

## 快速开始

### 1. 安装

安装 Python 依赖：

```bash
cd .claude/skills/oss-tools
pip install -r requirements.txt
```

### 2. 配置

在项目根目录创建 `.env` 文件，填入你的 OSS 凭证：

```env
JD_OSS_ACCESS_KEY_ID=your_access_key
JD_OSS_ACCESS_KEY_SECRET=your_secret_key
JD_OSS_ENDPOINT_URL=s3.cn-north-1.jdcloud-oss.com
JD_OSS_BUCKET_NAME=your_bucket
JD_OSS_REGION=cn-north-1
```

可以使用 `.env.example` 作为模板。

**支持的存储服务商：**
- 京东云 OSS ✓
- 阿里云 OSS ✓
- 腾讯云 COS ✓
- AWS S3 ✓
- MinIO ✓

详细配置示例请查看 `references/cloud_providers.md`。

### 3. 在 Claude Code 中使用

只需用自然语言向 Claude 提出请求：

**上传文件：**
- "上传这张图片到 OSS"
- "把 report.pdf 上传到云存储并给我链接"
- "把这个视频放到 OSS 上"

**处理 Markdown 图片：**
- "处理 README.md 中的图片"
- "上传我的 markdown 文件里的所有本地图片"
- "把 docs/guide.md 的本地图片链接转换为云端 URL"

Claude 会自动调用这个技能并为你处理上传！

## 使用示例

### 示例 1：上传截图

```
你: 上传 screenshot.png 到 OSS

Claude: 我来帮你上传 screenshot.png 到 OSS。
[上传文件]

✓ 上传成功！
- 文件：screenshot.png (324.56 KB)
- 访问链接：https://bucket.endpoint.com/uploads/screenshot.png

文件现在可以通过上面的链接访问了。
```

### 示例 2：发布 Markdown 文档

**处理前** (README.md 包含本地图片)：
```markdown
# 我的项目

![架构图](./images/arch.png)
![截图](../screenshots/demo.png)
```

```
你: 处理 README.md 中的图片

Claude: 我来处理 README.md 中的本地图片。
[上传图片并更新链接]

✓ 处理完成！
- 找到 2 张图片
- 上传成功：2 张
- 你的 README.md 现在使用云端托管的图片了
```

**处理后** (README.md 使用云端 URL)：
```markdown
# 我的项目

![架构图](https://bucket.endpoint.com/uploads/arch.png)
![截图](https://bucket.endpoint.com/uploads/demo.png)
```

### 示例 3：自定义目录组织

```
你: 上传 logo.png 到 OSS 的 "branding" 文件夹下

Claude: 我来把 logo.png 上传到 branding 目录。
[使用 --prefix branding 上传]

✓ 上传成功！
- 访问链接：https://bucket.endpoint.com/branding/logo.png
```

## 命令行使用

你也可以直接使用脚本：

### 上传单个文件

```bash
python .claude/skills/oss-tools/scripts/upload_file.py \
  --file photo.jpg \
  --prefix images
```

### 处理 Markdown 图片

```bash
python .claude/skills/oss-tools/scripts/process_markdown.py \
  --file README.md \
  --prefix docs/images
```

## 支持的文件类型

- **图片：** JPG, PNG, GIF, WebP, SVG, BMP
- **文档：** PDF, TXT, JSON, XML
- **媒体：** MP4, MP3, AVI, MOV, WAV
- **压缩包：** ZIP, TAR, GZ
- **其他：** 任何文件类型（将作为二进制上传）

## 常见使用场景

### 发布博客文章

在发布前上传本地图片：

```
你: 我需要发布这篇博客。处理 blog/my-post.md 中的图片
```

### 与团队分享文件

快速获取可分享链接：

```
你: 上传 presentation.pdf 和 quarterly-report.xlsx 到 OSS
```

### 迁移文档

将文档从本地图片转换为云端托管：

```
你: 处理 docs/ 文件夹下所有 markdown 文件中的图片
```

### 创建图片画廊

批量上传多张图片：

```
你: 上传 gallery/ 文件夹中的所有照片到 OSS 的 "gallery" 前缀下
```

## 配置技巧

### 使用前缀组织文件

使用有意义的目录前缀来组织文件：

```bash
--prefix images          # 网站图片
--prefix documents       # PDF 和文档
--prefix media/videos    # 视频内容
--prefix assets/icons    # UI 资源
```

### 安全最佳实践

1. **永远不要把 `.env` 提交到 Git** - 添加到 `.gitignore`
2. **尽可能使用只读密钥** - 只授予必要的权限
3. **定期轮换凭证** - 每 90 天更换一次访问密钥
4. **保持 `.env.example` 更新** - 帮助团队成员快速配置

## 故障排除

### "未找到 .env 配置文件"

**问题：** 找不到配置文件

**解决方案：** 在项目根目录创建 `.env` 文件并填入 OSS 凭证

### "Access Denied" 或 "403 Forbidden"

**问题：** 凭证无效或权限不足

**解决方案：**
1. 验证 Access Key ID 和 Secret 是否正确
2. 检查密钥是否有上传到存储桶的权限
3. 确保存储桶存在且名称正确

### "文件不存在"

**问题：** 文件路径无效

**解决方案：**
1. 检查文件路径是否正确
2. 如果相对路径不行，尝试使用绝对路径
3. 验证文件确实存在

### 连接超时

**问题：** 网络连接问题

**解决方案：**
1. 检查网络连接
2. 验证 endpoint URL 是否与你的区域匹配
3. 尝试禁用 VPN 或代理

### "未找到需要处理的本地图片链接"

**问题：** Markdown 中没有找到本地图片

**解决方案：**
- 如果所有图片已经使用 `http://` 或 `https://` URL，这是正常的
- 脚本只处理本地文件引用

## 高级用法

### 批量处理多个文件

```bash
# 处理目录下的所有 markdown 文件
for file in docs/*.md; do
  python .claude/skills/oss-tools/scripts/process_markdown.py \
    --file "$file" \
    --prefix docs/images
done
```

### 在 CI/CD 中使用

添加到部署流水线：

```yaml
# .github/workflows/deploy.yml
- name: 上传图片到 OSS
  run: |
    python .claude/skills/oss-tools/scripts/process_markdown.py \
      --file README.md \
      --prefix production/images
```

## 文件行为说明

- **覆盖：** 如果 OSS 中存在同名文件，将被覆盖
- **缓存：** 上传的文件带有 1 年缓存头，优化性能
- **预览：** 文件配置为内联显示（浏览器中可预览）
- **修改：** Markdown 文件会被就地修改（原内容被替换）

## 获取帮助

- **配置示例：** 查看 `references/cloud_providers.md`
- **技术细节：** 查看 `references/technical_details.md`
- **问题反馈：** 联系你的系统管理员

## 更新日志

### 版本 2.1.0（当前版本）
- ✨ 按照 Claude Code 最佳实践重新设计技能
- ✨ 添加完整的参考文档
- ✨ 改进用户体验和错误提示
- ✨ 更好地集成 Claude Code

### 版本 2.0.0
- 🔄 合并 oss-upload 和 md-image-upload 为统一工具
- 🔄 统一配置和错误处理
- 🔄 改进日志和输出格式

---

**需要更多帮助？** 问 Claude："如何配置 OSS Tools？" 或 "给我展示 OSS Tools 的使用示例"
