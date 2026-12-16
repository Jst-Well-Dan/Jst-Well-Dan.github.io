# Technical Details

This document provides in-depth technical information about the OSS Tools implementation.

## Architecture Overview

```
┌─────────────────────────────────────────┐
│         User / Claude Code              │
└──────────────┬──────────────────────────┘
               │
               ├──> upload_file.py       (Single file upload entry)
               │
               └──> process_markdown.py  (Markdown processing entry)
                         │
                         ├──> oss_client.py      (Shared core module)
                         │    ├── load_config()
                         │    ├── get_mime_type()
                         │    └── OSSClient class
                         │         ├── upload_file()
                         │         ├── file_exists()
                         │         └── get_base_url()
                         │
                         └──> S3-compatible OSS  (Cloud storage)
```

## Core Module: oss_client.py

### Configuration Loading

```python
def load_config():
    """Load OSS configuration from .env file"""
    # Search for .env in project root
    # Load environment variables with JD_OSS_ prefix
    # Validate required fields
    # Return config dictionary
```

**Environment Variables:**
- `JD_OSS_ACCESS_KEY_ID` - Access key ID (required)
- `JD_OSS_ACCESS_KEY_SECRET` - Access key secret (required)
- `JD_OSS_ENDPOINT_URL` - OSS endpoint URL (required)
- `JD_OSS_BUCKET_NAME` - Bucket name (required)
- `JD_OSS_REGION` - Region code (optional, defaults to `cn-north-1`)

**Search Strategy:**
1. Start from current working directory
2. Traverse up directory tree
3. Stop at first `.env` found or root
4. Raise error if not found

### MIME Type Detection

```python
def get_mime_type(file_path):
    """Detect MIME type based on file extension"""
    # Map common extensions to MIME types
    # Return detected type or 'application/octet-stream'
```

**Supported Types:**

| Extension | MIME Type |
|-----------|-----------|
| .jpg, .jpeg | image/jpeg |
| .png | image/png |
| .gif | image/gif |
| .webp | image/webp |
| .svg | image/svg+xml |
| .bmp | image/bmp |
| .pdf | application/pdf |
| .txt | text/plain |
| .json | application/json |
| .xml | application/xml |
| .mp4 | video/mp4 |
| .mp3 | audio/mpeg |
| .zip | application/zip |
| *(unknown)* | application/octet-stream |

### OSSClient Class

#### Initialization

```python
class OSSClient:
    def __init__(self):
        # Load configuration
        # Create boto3 S3 client
        # Disable proxy to avoid connection issues
```

**boto3 Configuration:**
```python
s3_client = boto3.client(
    's3',
    aws_access_key_id=config['access_key_id'],
    aws_secret_access_key=config['access_key_secret'],
    endpoint_url=f"https://{config['endpoint_url']}",
    region_name=config['region'],
    config=Config(
        signature_version='s3v4',
        s3={'addressing_style': 'virtual'}
    )
)
```

#### Upload Method

```python
def upload_file(self, file_path, oss_key, mime_type):
    """Upload file using presigned URL + requests"""
    # 1. Generate presigned PUT URL
    # 2. Read file content
    # 3. Upload via HTTP PUT
    # 4. Return access URL
```

**Why Presigned URL + requests?**

Instead of using `boto3.upload_file()` directly, this implementation:
1. Generates a presigned PUT URL
2. Uses `requests.put()` to upload

**Advantages:**
- Better compatibility with various S3-compatible services
- More control over HTTP headers
- Avoids boto3 edge case issues
- Supports custom caching and CDN headers

**Upload Headers:**
```python
headers = {
    'Content-Type': mime_type,           # Proper content type
    'Content-Disposition': 'inline',     # Enable browser preview
    'Cache-Control': 'public, max-age=31536000'  # 1-year cache
}
```

#### File Existence Check

```python
def file_exists(self, oss_key):
    """Check if file exists in OSS using HEAD request"""
    try:
        self.s3_client.head_object(
            Bucket=self.config['bucket_name'],
            Key=oss_key
        )
        return True
    except ClientError:
        return False
```

**Purpose:** Warn users before overwriting existing files.

#### URL Generation

```python
def get_base_url(self):
    """Generate base URL for bucket"""
    # Format: https://{bucket}.{endpoint}/{key}
    return f"https://{bucket}.{endpoint}"
```

## Upload Flow

### Single File Upload (upload_file.py)

```
1. Parse command-line arguments
   ├── --file (required)
   └── --prefix (optional, default: "uploads")

2. Validate file exists and is readable

3. Initialize OSSClient
   └── Load .env configuration

4. Prepare upload metadata
   ├── Extract filename
   ├── Construct OSS key: {prefix}/{filename}
   ├── Detect MIME type
   └── Get file size

5. Check if file exists in OSS
   └── Display warning if exists

6. Execute upload
   ├── Generate presigned URL
   ├── Read file content
   ├── HTTP PUT to presigned URL
   └── Verify response

7. Display results
   ├── File info (name, size, type)
   ├── OSS path
   └── Access URL
```

### Markdown Image Processing (process_markdown.py)

```
1. Parse command-line arguments
   ├── --file (required)
   └── --prefix (optional, default: "uploads")

2. Validate markdown file exists

3. Initialize OSSClient

4. Read markdown file content

5. Find local image references
   ├── Pattern: ![alt](path)
   ├── Exclude: http:// and https://
   └── Match extensions: png, jpg, jpeg, gif, webp, svg, bmp

6. For each local image:
   ├── Resolve path (relative/absolute)
   ├── Check if file exists locally
   ├── Construct OSS key
   ├── Upload to OSS
   ├── Replace link in content
   └── Track statistics

7. Write modified content back to file

8. Display statistics
   ├── Total images found
   ├── Successfully uploaded
   └── Failed uploads
```

## Regular Expression Pattern

```python
pattern = re.compile(
    r"!\[(.*?)\]\((?!https?://)(([^)]+\.(?:png|jpg|jpeg|gif|webp|svg|bmp)))\)",
    re.IGNORECASE
)
```

**Breakdown:**
- `!\[(.*?)\]` - Match `![alt text]`
- `\(` - Opening parenthesis
- `(?!https?://)` - Negative lookahead: exclude URLs starting with http:// or https://
- `([^)]+\.(?:png|jpg|jpeg|gif|webp|svg|bmp))` - Capture path ending with image extension
- `\)` - Closing parenthesis
- `re.IGNORECASE` - Case-insensitive matching

**Matches:**
- `![Screenshot](./images/shot.png)` ✓
- `![Icon](../assets/icon.jpg)` ✓
- `![Logo](logo.png)` ✓

**Skips:**
- `![Image](https://example.com/image.png)` ✗ (already online)
- `![Image](http://example.com/image.png)` ✗ (already online)
- `![Text](document.pdf)` ✗ (not image extension)

## Path Resolution Logic

### Absolute Paths

```python
if os.path.isabs(local_path):
    full_local_path = Path(local_path)
```

Examples:
- Windows: `C:\Users\user\image.png`
- Linux/Mac: `/home/user/image.png`

### Relative Paths

```python
else:
    full_local_path = markdown_dir / local_path
```

Examples (assuming markdown at `/docs/guide.md`):
- `./images/shot.png` → `/docs/images/shot.png`
- `../assets/icon.png` → `/assets/icon.png`
- `image.png` → `/docs/image.png`

## Error Handling

### Configuration Errors

```python
try:
    config = load_config()
except FileNotFoundError:
    print("[!] 错误: 未找到 .env 配置文件")
    sys.exit(1)
except KeyError as e:
    print(f"[!] 错误: 缺少配置项: {e}")
    sys.exit(1)
```

### File Access Errors

```python
try:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
except PermissionError:
    print(f"[!] 错误: 没有读取权限: {file_path}")
except UnicodeDecodeError:
    print(f"[!] 错误: 文件编码不是 UTF-8")
```

### Upload Errors

```python
try:
    response = requests.put(presigned_url, data=file_data, headers=headers)
    response.raise_for_status()
except requests.exceptions.Timeout:
    print("[!] 错误: 上传超时")
except requests.exceptions.ConnectionError:
    print("[!] 错误: 网络连接失败")
except requests.exceptions.HTTPError as e:
    print(f"[!] 错误: HTTP {e.response.status_code}")
```

## Performance Considerations

### File Size Limits

- **Single file:** No hard limit, depends on OSS provider
- **Recommended:** < 100MB for best performance
- **Large files:** Consider multipart upload (not currently implemented)

### Markdown Processing

- **Sequential uploads:** Images processed one by one
- **Future improvement:** Parallel uploads using threading/asyncio
- **Memory efficient:** Streams file content, doesn't load entire file into memory

### Network Optimization

```python
# Disable proxy to avoid connection issues
os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''
os.environ['http_proxy'] = ''
os.environ['https_proxy'] = ''
```

**Reason:** Some environments have proxy settings that interfere with S3 connections.

## Security Considerations

### Credential Storage

- ✓ Stored in `.env` file (not committed to git)
- ✓ Loaded at runtime only
- ✓ Not logged or printed
- ✗ Consider using cloud provider's SDK credential chain in production

### File Permissions

- Uploaded files are **publicly readable** by default
- Cache headers enable CDN caching
- Content-Disposition: inline enables browser preview

### Input Validation

- File paths validated before reading
- MIME types whitelisted by extension
- No arbitrary code execution
- No shell command injection

## Dependencies

### boto3 (AWS SDK for Python)

```
boto3>=1.26.0
```

**Purpose:** S3 client for presigned URL generation and file operations

### python-dotenv

```
python-dotenv>=1.0.0
```

**Purpose:** Load environment variables from `.env` file

### requests

```
requests>=2.28.0
```

**Purpose:** HTTP client for file upload via presigned URL

## Testing

### Unit Testing (Not Implemented Yet)

Suggested test cases:

```python
# test_oss_client.py
def test_load_config_success():
    # Test valid .env file
    pass

def test_load_config_missing():
    # Test missing .env file
    pass

def test_get_mime_type():
    # Test MIME type detection
    pass

def test_upload_file():
    # Test file upload with mock
    pass
```

### Integration Testing

```bash
# Create test file
echo "test content" > test.txt

# Test upload
python scripts/upload_file.py --file test.txt --prefix test

# Verify URL accessible
curl -I <returned_url>

# Cleanup
rm test.txt
```

## Future Enhancements

### Potential Improvements

1. **Parallel uploads** - Upload multiple files concurrently
2. **Resume capability** - Resume interrupted uploads
3. **Progress bars** - Visual upload progress
4. **Multipart upload** - Support for files > 100MB
5. **Dry run mode** - Preview changes without uploading
6. **Backup original** - Create backup before modifying markdown
7. **Custom URL format** - Support CDN domains
8. **Metadata** - Add custom metadata to uploaded files
9. **ACL control** - Fine-grained access control
10. **Logging** - Structured logging for debugging

### Backward Compatibility

Any future changes should maintain:
- CLI interface compatibility
- .env configuration format
- Support for existing scripts
