#!/usr/bin/env python3
"""
处理 Markdown 文件中的图片，上传到 OSS 并替换链接
"""

import re
import os
import sys
import argparse
from pathlib import Path

# 确保能从任何目录导入 oss_client 模块
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from oss_client import OSSClient, get_mime_type


def process_markdown_file(file_path, prefix='uploads'):
    """处理 Markdown 文件，上传图片到 OSS 并替换链接"""

    if not os.path.exists(file_path):
        print(f"[!] 错误: 文件不存在: {file_path}")
        return False

    print(f"\n{'='*60}")
    print(f"[*] 正在处理文件: {file_path}")
    print(f"{'='*60}\n")

    # 创建 OSS 客户端
    client = OSSClient()
    print(f"✓ OSS 连接成功")
    print(f"  - Bucket: {client.config['bucket_name']}\n")

    # 读取 Markdown 文件
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except Exception as e:
        print(f"[!] 错误: 无法读取文件: {e}")
        return False

    # 获取文件目录（用于解析相对路径）
    markdown_dir = Path(file_path).parent
    base_url = client.get_base_url()

    # 匹配本地图片（不包括 http/https 开头的）
    pattern = re.compile(
        r"!\[(.*?)\]\((?!https?://)(([^)]+\.(?:png|jpg|jpeg|gif|webp|svg|bmp)))\)",
        re.IGNORECASE
    )

    stats = {'uploaded': 0, 'failed': 0}

    def upload_and_replace(match):
        """上传图片并替换链接"""
        alt_text = match.group(1)
        local_path = match.group(2).strip().replace('\\', '/')

        # 解析完整路径
        if os.path.isabs(local_path):
            full_local_path = Path(local_path)
        else:
            full_local_path = markdown_dir / local_path

        # 检查文件是否存在
        if not full_local_path.exists():
            print(f"    [!] 警告: 本地文件不存在，跳过: {full_local_path}")
            stats['failed'] += 1
            return match.group(0)

        # 构建 OSS 路径（保留原始文件名）
        file_name = full_local_path.name
        oss_key = f"{prefix.strip('/')}/{file_name}"

        try:
            mime_type = get_mime_type(str(full_local_path))

            # 检查文件是否已存在（仅提示，不跳过）
            if client.file_exists(oss_key):
                print(f"    [!] 提示: 文件已存在，将覆盖: {file_name}")

            # 上传文件
            print(f"    [↑] 正在上传: {file_name}")
            print(f"        路径: {full_local_path}")
            print(f"        类型: {mime_type}")

            access_url = client.upload_file(str(full_local_path), oss_key, mime_type)

            if access_url:
                print(f"        ✓ 上传成功")
                stats['uploaded'] += 1

                # 构建新链接
                new_link = f"![{alt_text}]({access_url})"
                print(f"    [->] 链接已替换: {local_path} -> {access_url}\n")
                return new_link
            else:
                print(f"        [!] 上传失败\n")
                stats['failed'] += 1
                return match.group(0)

        except Exception as e:
            print(f"    [!] 错误: 处理文件失败: {file_name}")
            print(f"        {e}\n")
            stats['failed'] += 1
            return match.group(0)

    # 替换所有本地图片链接
    new_content, total_matches = pattern.subn(upload_and_replace, content)

    # 写回文件
    if total_matches > 0:
        try:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)

            print(f"\n{'='*60}")
            print(f"✓ 处理完成！")
            print(f"{'='*60}")
            print(f"文件: {file_path}")
            print(f"找到图片: {total_matches} 个")
            print(f"  - 上传成功: {stats['uploaded']} 个")
            print(f"  - 失败: {stats['failed']} 个")
            print(f"{'='*60}\n")

            return True

        except Exception as e:
            print(f"[!] 错误: 无法写入文件: {e}")
            return False
    else:
        print(f"\n[*] 文件中未找到需要处理的本地图片链接。\n")
        return True


def main():
    parser = argparse.ArgumentParser(
        description='处理 Markdown 文件中的图片，上传到 OSS 并替换链接',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python process_markdown.py --file README.md
  python process_markdown.py --file docs/guide.md --prefix docs/images
        """
    )

    parser.add_argument(
        '--file',
        required=True,
        help='Markdown 文件路径'
    )

    parser.add_argument(
        '--prefix',
        default='uploads',
        help='OSS 中的目录前缀（默认: uploads）'
    )

    args = parser.parse_args()

    success = process_markdown_file(args.file, args.prefix)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()
