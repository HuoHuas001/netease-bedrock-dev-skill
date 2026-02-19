"""
网易我的世界开发者文档爬虫
从 mc.163.com 抓取 ModAPI/Apollo/PresetAPI 文档，转为 Markdown
"""

import os
import re
import time
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from markdownify import markdownify as md, MarkdownConverter

BASE_URL = "https://mc.163.com/dev/mcmanual/mc-dev/mcdocs/"
INDEX_URL = "https://mc.163.com/dev/mcmanual/mc-dev/mcdocs/0-%E6%A6%82%E8%BF%B0/0-%E6%A6%82%E8%BF%B0.html"
OUTPUT_DIR = Path("E:/Project/Netease/mcdocs/docs")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Referer": "https://mc.163.com/dev/mcmanual/mc-dev/mcdocs/",
}

SESSION = requests.Session()
SESSION.headers.update(HEADERS)


def extract_links_from_index():
    """从线上索引页面提取所有文档链接"""
    print(f"    正在获取索引页: {INDEX_URL}")
    html_text = fetch_page(INDEX_URL)
    if not html_text:
        print("  [ERROR] 无法获取索引页面")
        return []

    class LinkExtractor(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = set()
        def handle_starttag(self, tag, attrs):
            if tag == 'a':
                for name, value in attrs:
                    if name == 'href' and value and 'mcdocs/' in value and '163.com' in value:
                        url = value.split('?')[0].split('#')[0]
                        self.links.add(url)

    parser = LinkExtractor()
    parser.feed(html_text)
    return sorted(parser.links)


def url_to_filepath(url):
    """将 URL 转换为本地文件路径，例如：
    https://mc.163.com/.../mcdocs/1-ModAPI/接口/物理.html
    -> docs/1-ModAPI/接口/物理.md
    """
    decoded = urllib.parse.unquote(url)
    # 取 mcdocs/ 之后的部分
    path_part = decoded.split("mcdocs/")[1]
    # .html -> .md
    path_part = re.sub(r"\.html$", ".md", path_part)
    return OUTPUT_DIR / path_part


def fetch_page(url):
    """抓取页面并返回 HTML 文本"""
    try:
        resp = SESSION.get(url, timeout=30)
        resp.raise_for_status()
        resp.encoding = 'utf-8'
        return resp.text
    except Exception as e:
        print(f"  [ERROR] 抓取失败: {url} -> {e}")
        return None


def extract_content(html_text):
    """从 VuePress 页面中提取正文内容，返回 (title, content_html)"""
    soup = BeautifulSoup(html_text, 'html.parser')

    # VuePress 内容区域
    content_div = (
        soup.find('div', class_='theme-default-content') or
        soup.find('div', class_='content__default') or
        soup.find('div', class_='page') or
        soup.find('main')
    )

    if not content_div:
        # 尝试找 .custom-content 或类似的
        content_div = soup.find('div', class_=re.compile(r'content'))

    if not content_div:
        return None, None

    # 提取标题
    title_tag = content_div.find(['h1', 'h2'])
    title = title_tag.get_text(strip=True) if title_tag else None

    # 移除导航链接等无关内容
    for nav in content_div.find_all('div', class_=re.compile(r'page-nav|page-edit|sidebar')):
        nav.decompose()

    return title, str(content_div)


def html_to_markdown(html_content):
    """将 HTML 转换为 Markdown"""
    if not html_content:
        return ""

    # 使用 markdownify 转换
    result = md(
        html_content,
        heading_style="atx",
        bullets="-",
        strip=['script', 'style', 'nav'],
    )

    # 清理多余空行
    result = re.sub(r'\n{3,}', '\n\n', result)
    # 清理行尾空格
    result = re.sub(r' +\n', '\n', result)
    return result.strip() + '\n'


def save_markdown(filepath, content):
    """保存 Markdown 文件"""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)


def main():
    print("=" * 60)
    print("网易我的世界开发者文档爬虫")
    print("=" * 60)

    # 1. 提取链接
    print("\n[1] 从线上索引页提取文档链接...")
    urls = extract_links_from_index()
    print(f"    共找到 {len(urls)} 个文档页面")

    # 2. 创建输出目录
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # 3. 逐个抓取并转换
    success = 0
    failed = 0
    skipped = 0

    for i, url in enumerate(urls, 1):
        filepath = url_to_filepath(url)
        decoded_url = urllib.parse.unquote(url)
        short_path = str(filepath.relative_to(OUTPUT_DIR))

        # 检查是否已存在
        if filepath.exists():
            print(f"[{i}/{len(urls)}] 跳过 (已存在): {short_path}")
            skipped += 1
            continue

        print(f"[{i}/{len(urls)}] 抓取: {short_path}")

        html_text = fetch_page(url)
        if not html_text:
            failed += 1
            continue

        title, content_html = extract_content(html_text)
        if not content_html:
            print(f"  [WARN] 未找到正文内容，跳过")
            failed += 1
            continue

        markdown = html_to_markdown(content_html)
        if not markdown or len(markdown.strip()) < 10:
            print(f"  [WARN] 转换后内容过短，跳过")
            failed += 1
            continue

        save_markdown(filepath, markdown)
        success += 1
        print(f"  -> 已保存 ({len(markdown)} 字符)")

        # 请求间隔，避免被限流
        time.sleep(0.5)

    # 4. 汇总
    print("\n" + "=" * 60)
    print(f"完成! 成功: {success}, 失败: {failed}, 跳过: {skipped}, 总计: {len(urls)}")
    print(f"输出目录: {OUTPUT_DIR}")
    print("=" * 60)


if __name__ == "__main__":
    main()
