# Cloud Provider Configuration Guide

This document provides detailed configuration examples for different S3-compatible cloud storage providers.

## Supported Providers

| Provider | Compatibility | S3 Protocol |
|----------|--------------|-------------|
| JD Cloud OSS | ✓ Full | Native |
| Aliyun OSS | ✓ Full | S3 compatible mode |
| Tencent COS | ✓ Full | S3 compatible mode |
| AWS S3 | ✓ Full | Native |
| MinIO | ✓ Full | Native |

## Configuration Examples

### JD Cloud OSS (京东云对象存储)

```env
JD_OSS_ACCESS_KEY_ID=your_jd_access_key
JD_OSS_ACCESS_KEY_SECRET=your_jd_secret_key
JD_OSS_ENDPOINT_URL=s3.cn-north-1.jdcloud-oss.com
JD_OSS_BUCKET_NAME=your_bucket_name
JD_OSS_REGION=cn-north-1
```

**Available Regions:**
- `cn-north-1` - Beijing
- `cn-south-1` - Guangzhou
- `cn-east-1` - Suqian
- `cn-east-2` - Shanghai

### Aliyun OSS (阿里云对象存储)

```env
JD_OSS_ACCESS_KEY_ID=your_aliyun_access_key
JD_OSS_ACCESS_KEY_SECRET=your_aliyun_secret_key
JD_OSS_ENDPOINT_URL=oss-cn-hangzhou.aliyuncs.com
JD_OSS_BUCKET_NAME=your_bucket_name
JD_OSS_REGION=cn-hangzhou
```

**Available Regions:**
- `cn-hangzhou` - Hangzhou
- `cn-shanghai` - Shanghai
- `cn-beijing` - Beijing
- `cn-shenzhen` - Shenzhen
- `cn-hongkong` - Hong Kong

**Note:** Use OSS endpoint, not S3 endpoint format.

### Tencent COS (腾讯云对象存储)

```env
JD_OSS_ACCESS_KEY_ID=your_tencent_secret_id
JD_OSS_ACCESS_KEY_SECRET=your_tencent_secret_key
JD_OSS_ENDPOINT_URL=cos.ap-beijing.myqcloud.com
JD_OSS_BUCKET_NAME=your_bucket_name
JD_OSS_REGION=ap-beijing
```

**Available Regions:**
- `ap-beijing` - Beijing
- `ap-shanghai` - Shanghai
- `ap-guangzhou` - Guangzhou
- `ap-chengdu` - Chengdu
- `ap-hongkong` - Hong Kong

### AWS S3 (Amazon S3)

```env
JD_OSS_ACCESS_KEY_ID=your_aws_access_key
JD_OSS_ACCESS_KEY_SECRET=your_aws_secret_key
JD_OSS_ENDPOINT_URL=s3.amazonaws.com
JD_OSS_BUCKET_NAME=your_bucket_name
JD_OSS_REGION=us-east-1
```

**Common Regions:**
- `us-east-1` - US East (N. Virginia)
- `us-west-2` - US West (Oregon)
- `eu-west-1` - EU (Ireland)
- `ap-northeast-1` - Asia Pacific (Tokyo)

**Note:** For AWS S3, you can omit `JD_OSS_ENDPOINT_URL` or use `s3.amazonaws.com`.

### MinIO (Self-hosted)

```env
JD_OSS_ACCESS_KEY_ID=minioadmin
JD_OSS_ACCESS_KEY_SECRET=minioadmin
JD_OSS_ENDPOINT_URL=localhost:9000
JD_OSS_BUCKET_NAME=mybucket
JD_OSS_REGION=us-east-1
```

**Note:** Use `http://localhost:9000` for local development, or your MinIO server's public URL.

## Obtaining Credentials

### JD Cloud OSS

1. Log in to [JD Cloud Console](https://console.jdcloud.com/)
2. Navigate to "Object Storage Service" (对象存储)
3. Create or select a bucket
4. Go to "Access Key Management" (访问密钥管理)
5. Create or view Access Key ID and Secret Key

### Aliyun OSS

1. Log in to [Aliyun Console](https://oss.console.aliyun.com/)
2. Navigate to "Object Storage Service"
3. Create or select a bucket
4. Go to "AccessKey Management" in user dropdown
5. Create or view Access Key ID and Secret

### Tencent COS

1. Log in to [Tencent Cloud Console](https://console.cloud.tencent.com/cos)
2. Navigate to "Cloud Object Storage"
3. Create or select a bucket
4. Go to "API Key Management" (API密钥管理)
5. Create or view SecretId and SecretKey

### AWS S3

1. Log in to [AWS Console](https://console.aws.amazon.com/)
2. Navigate to IAM (Identity and Access Management)
3. Create or select a user
4. Go to "Security credentials"
5. Create Access Key

## Permissions Required

The OSS access key must have the following permissions:

- **Read:** `GetObject`, `HeadObject`, `ListBucket`
- **Write:** `PutObject`
- **Delete:** `DeleteObject` (optional, only if overwriting)

### Example Policy (AWS S3 Format)

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:GetObject",
        "s3:PutObject",
        "s3:HeadObject",
        "s3:DeleteObject"
      ],
      "Resource": "arn:aws:s3:::your-bucket-name/*"
    },
    {
      "Effect": "Allow",
      "Action": [
        "s3:ListBucket"
      ],
      "Resource": "arn:aws:s3:::your-bucket-name"
    }
  ]
}
```

## Troubleshooting

### Connection Timeout

**Symptom:** Upload fails with connection timeout
**Causes:**
- Incorrect endpoint URL
- Network connectivity issues
- Firewall blocking outbound connections

**Solutions:**
1. Verify endpoint URL matches your provider and region
2. Test network connectivity: `ping your_endpoint_url`
3. Check firewall settings

### Access Denied

**Symptom:** Error message "Access Denied" or "403 Forbidden"
**Causes:**
- Incorrect Access Key ID or Secret
- Insufficient permissions
- Bucket policy restrictions

**Solutions:**
1. Verify credentials are correct
2. Check IAM/RAM policy permissions
3. Review bucket policy settings

### Bucket Not Found

**Symptom:** Error message "NoSuchBucket" or "404 Not Found"
**Causes:**
- Bucket name incorrect
- Bucket doesn't exist
- Wrong region

**Solutions:**
1. Verify bucket name is correct
2. Check if bucket exists in console
3. Ensure region matches bucket location

### Invalid Region

**Symptom:** Error message about invalid region
**Causes:**
- Region mismatch between config and bucket
- Region format incorrect for provider

**Solutions:**
1. Check bucket's actual region in console
2. Update `JD_OSS_REGION` to match
3. Verify region format matches provider's convention

## Security Best Practices

1. **Use IAM roles when possible** - For AWS EC2/ECS, use instance roles instead of access keys
2. **Rotate credentials regularly** - Change access keys every 90 days
3. **Use least privilege** - Grant only necessary permissions
4. **Never commit .env to git** - Add `.env` to `.gitignore`
5. **Use separate keys per environment** - Different keys for dev/staging/production
6. **Enable MFA for console access** - Protect against credential theft
7. **Monitor access logs** - Review OSS access logs regularly
8. **Use bucket policies** - Restrict access by IP or VPC if possible

## URL Format Reference

After uploading, files are accessible via these URL patterns:

### JD Cloud OSS
```
https://{bucket}.s3.{region}.jdcloud-oss.com/{path}
```

### Aliyun OSS
```
https://{bucket}.{region}.aliyuncs.com/{path}
```

### Tencent COS
```
https://{bucket}.cos.{region}.myqcloud.com/{path}
```

### AWS S3
```
https://{bucket}.s3.amazonaws.com/{path}
https://{bucket}.s3.{region}.amazonaws.com/{path}
```

### MinIO
```
http://{endpoint}/{bucket}/{path}
https://{endpoint}/{bucket}/{path}
```

## Testing Configuration

To verify your configuration is correct:

```bash
# Test single file upload
python .claude/skills/oss-tools/scripts/upload_file.py \
  --file test.txt \
  --prefix test

# Expected output:
# ✓ OSS 连接成功
#   - Bucket: your_bucket_name
# ✓ 上传成功！
# 访问链接: https://...
```

If successful, you'll receive an access URL. Open it in a browser to confirm the file is accessible.
