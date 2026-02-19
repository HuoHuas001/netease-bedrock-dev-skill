"""
清理爬取下来的 Markdown 文件：
1. 去掉图片（包括 base64 和 URL 引用）
2. 清理 heading 中的锚点链接 [#](#xxx)
3. 去掉零宽空格
4. 清理多余空行
"""

import re
from pathlib import Path

DOCS_DIR = Path("E:/Project/Netease/mcdocs/docs")


def clean_markdown(content):
    # 1. 去掉图片（![xxx](xxx) 格式）
    content = re.sub(r'!\[[^\]]*\]\([^\)]+\)', '', content)

    # 2. 清理 heading 中的锚点: # [#](#xxx) 标题 -> # 标题
    content = re.sub(r'^(#{1,6})\s*\[#\]\(#[^\)]*\)\s*', r'\1 ', content, flags=re.MULTILINE)

    # 3. 去掉零宽空格 ​ (U+200B) 和其他不可见字符
    content = content.replace('\u200b', '')
    content = content.replace('\u200c', '')
    content = content.replace('\u200d', '')
    content = content.replace('\ufeff', '')

    # 4. 清理连续多个空行为最多两个换行
    content = re.sub(r'\n{3,}', '\n\n', content)

    # 5. 清理行尾空格
    content = re.sub(r' +\n', '\n', content)

    return content.strip() + '\n'


def main():
    md_files = list(DOCS_DIR.rglob('*.md'))
    print(f"找到 {len(md_files)} 个 Markdown 文件")

    for i, f in enumerate(md_files, 1):
        with open(f, 'r', encoding='utf-8') as fh:
            original = fh.read()

        cleaned = clean_markdown(original)

        if cleaned != original:
            with open(f, 'w', encoding='utf-8') as fh:
                fh.write(cleaned)
            short = f.relative_to(DOCS_DIR)
            print(f"[{i}/{len(md_files)}] 已清理: {short}")
        else:
            short = f.relative_to(DOCS_DIR)
            print(f"[{i}/{len(md_files)}] 无需修改: {short}")

    print("\n清理完成!")


if __name__ == "__main__":
    main()
