#!/usr/bin/env python3
"""
OSS 客户端核心模块
提供统一的配置加载、MIME 类型检测和文件上传功能
"""

import os
import sys
import mimetypes
from pathlib import Path
from dotenv import load_dotenv
import boto3
from botocore.exceptions import ClientError
from botocore.config import Config
import requests


def load_config():
    """从 .env 文件加载 OSS 配置"""
    # 脚本路径: utility_tools/oss-tools/scripts/oss_client.py
    # .env 文件在 scripts 同级目录（oss-tools/）
    # 使用 resolve() 确保获取绝对路径，避免在不同工作目录下调用时路径计算错误
    env_path = Path(__file__).resolve().parent.parent / '.env'

    if not env_path.exists():
        print(f"[!] 错误: 未找到 .env 配置文件: {env_path}")
        sys.exit(1)

    load_dotenv(env_path)

    config = {
        'access_key_id': os.getenv('JD_OSS_ACCESS_KEY_ID'),
        'access_key_secret': os.getenv('JD_OSS_ACCESS_KEY_SECRET'),
        'endpoint': os.getenv('JD_OSS_ENDPOINT_URL'),
        'bucket_name': os.getenv('JD_OSS_BUCKET_NAME'),
        'region': os.getenv('JD_OSS_REGION', 'cn-north-1')  # 支持配置 region
    }

    # 验证配置
    required_keys = ['access_key_id', 'access_key_secret', 'endpoint', 'bucket_name']
    missing = [k for k in required_keys if not config[k]]
    if missing:
        print(f"[!] 错误: .env 文件中缺少以下配置: {', '.join(missing)}")
        sys.exit(1)

    return config


def get_mime_type(file_path):
    """获取文件的 MIME 类型（支持多种文件类型）"""
    mime_type, _ = mimetypes.guess_type(file_path)

    if mime_type:
        return mime_type

    # 如果无法检测，根据扩展名设置
    ext = Path(file_path).suffix.lower()
    mime_map = {
        # 图片
        '.jpg': 'image/jpeg',
        '.jpeg': 'image/jpeg',
        '.png': 'image/png',
        '.gif': 'image/gif',
        '.webp': 'image/webp',
        '.svg': 'image/svg+xml',
        '.bmp': 'image/bmp',
        # 文档
        '.pdf': 'application/pdf',
        '.txt': 'text/plain',
        '.json': 'application/json',
        '.xml': 'application/xml',
        # 视频
        '.mp4': 'video/mp4',
        '.avi': 'video/x-msvideo',
        '.mov': 'video/quicktime',
        '.wmv': 'video/x-ms-wmv',
        '.flv': 'video/x-flv',
        # 音频
        '.mp3': 'audio/mpeg',
        '.wav': 'audio/wav',
        '.ogg': 'audio/ogg',
        '.m4a': 'audio/mp4',
        # 压缩包
        '.zip': 'application/zip',
        '.tar': 'application/x-tar',
        '.gz': 'application/gzip',
    }

    return mime_map.get(ext, 'application/octet-stream')


class OSSClient:
    """OSS 客户端，封装文件上传功能"""

    def __init__(self, config=None):
        """初始化 OSS 客户端"""
        self.config = config or load_config()
        self.s3_client = None
        self._connect()

    def _connect(self):
        """连接到 OSS 服务"""
        try:
            boto_config = Config(
                signature_version='s3v4',
                s3={
                    'addressing_style': 'virtual',
                    'payload_signing_enabled': True
                }
            )

            self.s3_client = boto3.client(
                's3',
                aws_access_key_id=self.config['access_key_id'],
                aws_secret_access_key=self.config['access_key_secret'],
                endpoint_url=f"https://{self.config['endpoint']}",
                region_name=self.config['region'],
                config=boto_config
            )

            # 测试连接
            self.s3_client.head_bucket(Bucket=self.config['bucket_name'])

        except Exception as e:
            print(f"[!] 错误: 无法连接到 OSS")
            print(f"    {e}")
            sys.exit(1)

    def file_exists(self, oss_key):
        """检查文件是否存在于 OSS"""
        try:
            self.s3_client.head_object(Bucket=self.config['bucket_name'], Key=oss_key)
            return True
        except ClientError as e:
            if e.response['Error']['Code'] == '404':
                return False
            else:
                raise

    def upload_file(self, file_path, oss_key, mime_type=None):
        """
        上传文件到 OSS

        Args:
            file_path: 本地文件路径
            oss_key: OSS 存储路径（包含前缀和文件名）
            mime_type: MIME 类型（可选，自动检测）

        Returns:
            访问 URL（成功）或 None（失败）
        """
        # 检查文件
        if not os.path.exists(file_path):
            print(f"[!] 错误: 文件不存在: {file_path}")
            return None

        if not os.path.isfile(file_path):
            print(f"[!] 错误: 路径不是文件: {file_path}")
            return None

        # 自动检测 MIME 类型
        if not mime_type:
            mime_type = get_mime_type(file_path)

        # 上传文件（使用预签名 URL + requests）
        try:
            # 生成预签名 URL
            presigned_url = self.s3_client.generate_presigned_url(
                'put_object',
                Params={
                    'Bucket': self.config['bucket_name'],
                    'Key': oss_key,
                    'ContentType': mime_type
                },
                ExpiresIn=3600
            )

            # 使用 requests 上传（禁用代理）
            with open(file_path, 'rb') as f:
                headers = {
                    'Content-Type': mime_type,
                    'Content-Disposition': 'inline',
                    'Cache-Control': 'public, max-age=31536000'
                }
                # 禁用代理
                proxies = {
                    'http': None,
                    'https': None
                }
                response = requests.put(presigned_url, data=f, headers=headers, proxies=proxies)
                response.raise_for_status()

            # 构建访问 URL
            access_url = f"https://{self.config['bucket_name']}.{self.config['endpoint']}/{oss_key}"
            return access_url

        except requests.exceptions.RequestException as e:
            print(f"[!] 上传失败: {e}")
            return None
        except Exception as e:
            print(f"[!] 上传过程中发生错误: {e}")
            return None

    def get_base_url(self):
        """获取 OSS 基础 URL"""
        return f"https://{self.config['bucket_name']}.{self.config['endpoint']}"
