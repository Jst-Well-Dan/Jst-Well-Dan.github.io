#!/usr/bin/env python3
"""
OSS 文件上传脚本
支持图片、PDF、音视频等多种文件类型
"""

import os
import sys
import argparse
from pathlib import Path

# 确保能从任何目录导入 oss_client 模块
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from oss_client import OSSClient, get_mime_type


def upload_file(file_path, prefix='uploads'):
    """上传文件到 OSS"""

    # 验证文件
    if not os.path.exists(file_path):
        print(f"[!] 错误: 文件不存在: {file_path}")
        return None

    if not os.path.isfile(file_path):
        print(f"[!] 错误: 路径不是文件: {file_path}")
        return None

    # 创建 OSS 客户端
    client = OSSClient()
    print(f"✓ OSS 连接成功")
    print(f"  - Bucket: {client.config['bucket_name']}")

    # 准备上传
    file_name = Path(file_path).name
    oss_key = f"{prefix.strip('/')}/{file_name}"
    mime_type = get_mime_type(file_path)
    file_size = os.path.getsize(file_path)

    print(f"\n[*] 准备上传文件")
    print(f"    文件: {file_name}")
    print(f"    大小: {file_size / 1024:.2f} KB")
    print(f"    类型: {mime_type}")
    print(f"    OSS 路径: {oss_key}")

    # 检查文件是否已存在
    if client.file_exists(oss_key):
        print(f"\n[!] 提示: 文件已存在于 OSS，将覆盖")

    # 上传文件
    print(f"\n[↑] 正在上传...")
    access_url = client.upload_file(file_path, oss_key, mime_type)

    if access_url:
        print(f"\n✓ 上传成功！")
        print(f"\n{'='*60}")
        print(f"文件名: {file_name}")
        print(f"OSS 路径: {oss_key}")
        print(f"访问链接: {access_url}")
        print(f"{'='*60}\n")
        return access_url
    else:
        return None


def main():
    parser = argparse.ArgumentParser(
        description='上传文件到 OSS',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python upload_file.py --file image.png
  python upload_file.py --file document.pdf --prefix documents
  python upload_file.py --file video.mp4 --prefix media/videos
        """
    )

    parser.add_argument(
        '--file',
        required=True,
        help='要上传的文件路径'
    )

    parser.add_argument(
        '--prefix',
        default='uploads',
        help='OSS 中的目录前缀（默认: uploads）'
    )

    args = parser.parse_args()

    # 上传文件
    result = upload_file(args.file, args.prefix)

    if result:
        sys.exit(0)
    else:
        sys.exit(1)


if __name__ == '__main__':
    main()
