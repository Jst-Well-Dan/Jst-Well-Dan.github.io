---
name: oss-tools
description: 上传文件到 OSS 和处理 Markdown 图片。触发词：上传到 OSS、上传图片到云端、处理 markdown 图片、本地图片转在线链接。支持京东云 OSS、阿里云、腾讯云 COS、AWS S3、MinIO。
---

# OSS Tools

Unified OSS file management toolkit supporting single file uploads and batch Markdown image processing.

## Features

1. **Single File Upload** - Upload any file type to OSS and get access URL
2. **Markdown Image Processing** - Batch upload local images referenced in Markdown and replace with OSS URLs

Supports images (PNG, JPG, GIF, WebP, SVG), documents (PDF, TXT), media (MP4, MP3), and archives (ZIP, TAR).

## When to Use

Invoke this skill when users need to:

- Upload individual files to cloud storage
- Get shareable URLs for files
- Publish Markdown documents with local images
- Batch process multiple image references
- Migrate local assets to cloud storage

**Trigger examples:**
- "Upload this image to OSS"
- "Upload document.pdf to object storage"
- "Process images in README.md"
- "Convert local images to online links in my markdown"
- "Upload video.mp4 and give me the link"

## Response Pattern

### Single File Upload Workflow

When user requests uploading a single file:

1. **Verify prerequisites:**
   ```bash
   # Check if .env exists in skill directory
   ls .claude/skills/oss-tools/.env
   ```

2. **Confirm details with user:**
   - Target file path
   - Optional: custom prefix (default: `uploads`)

3. **Execute upload:**
   ```bash
   python .claude/skills/oss-tools/scripts/upload_file.py \
     --file "<file_path>" \
     [--prefix "<prefix>"]
   ```

4. **Report results:**
   - File name and size
   - OSS path
   - Access URL (clickable)
   - Any warnings (e.g., file already exists, will be overwritten)

**Example interaction:**
```
User: Upload photo.jpg to OSS
Claude: Uploading photo.jpg...
[Execute command]
✓ Upload successful!
- File: photo.jpg (256.45 KB)
- OSS Path: uploads/photo.jpg
- Access URL: https://bucket.endpoint.com/uploads/photo.jpg
```

### Markdown Image Processing Workflow

When user requests processing Markdown images:

1. **Verify prerequisites:**
   ```bash
   # Check if .env exists in skill directory and markdown file exists
   ls .claude/skills/oss-tools/.env && ls <markdown_file>
   ```

2. **Confirm details with user:**
   - Markdown file path
   - Optional: custom prefix (default: `uploads`)

3. **Execute processing:**
   ```bash
   python .claude/skills/oss-tools/scripts/process_markdown.py \
     --file "<markdown_file>" \
     [--prefix "<prefix>"]
   ```

4. **Report results:**
   - Total images found
   - Upload success/failure count
   - Modified file path
   - List of replaced URLs

**Example interaction:**
```
User: Process images in README.md
Claude: Processing README.md images...
[Execute command]
✓ Processing complete!
- File: README.md
- Images found: 3
- Uploaded successfully: 3
- Failed: 0
- All local image paths have been replaced with OSS URLs
```

## Script Parameters

### upload_file.py
- `--file` (required): Path to file to upload
- `--prefix` (optional): OSS directory prefix (default: `uploads`)

### process_markdown.py
- `--file` (required): Path to Markdown file
- `--prefix` (optional): OSS directory prefix (default: `uploads`)

## Configuration

Both scripts require OSS configuration in skill directory `.env` file (`~/.claude/skills/oss-tools/.env`):

```env
JD_OSS_ACCESS_KEY_ID=your_access_key
JD_OSS_ACCESS_KEY_SECRET=your_secret_key
JD_OSS_ENDPOINT_URL=your_endpoint
JD_OSS_BUCKET_NAME=your_bucket
JD_OSS_REGION=cn-north-1  # Optional, defaults to cn-north-1
```

**Important:** The `.env` file is located in the skill directory (not the project directory). This allows the same OSS credentials to be used across all projects. If missing, guide user to create it using `.env.example` as template.

## Behavior Notes

- **File Overwriting:** Existing files with same name in OSS will be overwritten (warning displayed)
- **Path Resolution:** Markdown processor handles relative paths (`./`, `../`) and absolute paths
- **URL Detection:** Markdown processor skips images already using http/https URLs
- **In-place Modification:** Markdown files are modified directly (original replaced)
- **MIME Type:** Automatically detected based on file extension

## Error Handling

If script execution fails, check common issues:

1. **Missing configuration:**
   - Error: "未找到 .env 配置文件"
   - Solution: Create `.env` in skill directory (`~/.claude/skills/oss-tools/.env`) with required credentials

2. **File not found:**
   - Error: "文件不存在"
   - Solution: Verify file path is correct and accessible

3. **OSS connection failure:**
   - Error: Connection timeout or "Access Denied"
   - Solution: Verify credentials, endpoint URL, and network connectivity

4. **No images processed:**
   - Message: "未找到需要处理的本地图片链接"
   - Explanation: All images already use online URLs or no images found

## Best Practices

1. **Organize with prefixes:**
   ```bash
   --prefix images          # For image files
   --prefix documents       # For PDFs and docs
   --prefix media/videos    # For video content
   ```

2. **Batch process multiple files:**
   ```bash
   # Process all markdown files in directory
   for file in docs/*.md; do
     python scripts/process_markdown.py --file "$file" --prefix docs/images
   done
   ```

3. **Secure credentials:**
   - Never commit `.env` to version control
   - Use `.env.example` as template
   - Keep access keys confidential

## Supporting Files

- **README.md** - Complete documentation with technical details, cloud compatibility, troubleshooting
- **requirements.txt** - Python dependencies (`boto3`, `python-dotenv`, `requests`)
- **scripts/oss_client.py** - Shared core module (config loading, MIME detection, S3 client)
- **scripts/upload_file.py** - Single file upload entry point
- **scripts/process_markdown.py** - Markdown processing entry point

## Installation

Before first use, install dependencies:

```bash
cd .claude/skills/oss-tools
pip install -r requirements.txt
```

## Cloud Compatibility

Compatible with S3-protocol services:
- JD Cloud OSS ✓
- Aliyun OSS ✓ (S3 mode)
- Tencent COS ✓ (S3 mode)
- AWS S3 ✓
- MinIO ✓

See README.md for endpoint configuration examples.
