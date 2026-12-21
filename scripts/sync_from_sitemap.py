#!/usr/bin/env python3
"""
Sync published prompts, categories, and collections from https://promptpins.in/sitemap.xml
into LATEST-PROMPTS.md and README.md.
"""

from pathlib import Path
import re
import urllib.request
import xml.etree.ElementTree as ET

SITEMAP_URL = "https://promptpins.in/sitemap.xml"
NS = {
    "s": "http://www.sitemaps.org/schemas/sitemap/0.9",
    "i": "http://www.google.com/schemas/sitemap-image/1.1",
}

REPO_ROOT = Path(__file__).resolve().parent.parent
README_PATH = REPO_ROOT / "README.md"
LATEST_PATH = REPO_ROOT / "LATEST-PROMPTS.md"


def slug_to_title(url: str) -> str:
    slug = url.rstrip("/").split("/")[-1]
    return " ".join(part.capitalize() for part in slug.split("-") if part)


def escape_md_cell(text: str) -> str:
    cleaned = " ".join(text.split())
    return cleaned.replace("|", "\\|").replace("[", "\\[").replace("]", "\\]")


def clean_category_title(title: str) -> str:
    if title.endswith(" Prompts AI Prompts"):
        return title[: -len(" AI Prompts")]
    return title


def fetch_sitemap() -> ET.Element:
    req = urllib.request.Request(
        SITEMAP_URL,
        headers={"User-Agent": "PromptPins-GitHub-Sync/1.0 (+https://promptpins.in/)"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = resp.read()
    return ET.fromstring(data)


def extract_entries(root: ET.Element):
    prompts, categories, collections = [], [], []
    for url_el in root.findall("s:url", NS):
        loc_el = url_el.find("s:loc", NS)
        if loc_el is None or not loc_el.text:
            continue
        loc = loc_el.text.strip()
        lastmod_el = url_el.find("s:lastmod", NS)
        lastmod = lastmod_el.text.strip() if lastmod_el is not None and lastmod_el.text else ""
        title_el = url_el.find("i:image/i:title", NS)
        title = title_el.text.strip() if title_el is not None and title_el.text else slug_to_title(loc)

        if "/prompt/" in loc:
            prompts.append({"title": title, "url": loc, "lastmod": lastmod})
        elif "/category/" in loc:
            categories.append({"title": clean_category_title(title), "url": loc, "lastmod": lastmod})
        elif "/collection/" in loc:
            collections.append({"title": title, "url": loc, "lastmod": lastmod})

    return prompts, categories, collections


def build_latest_md(prompts, categories, collections) -> str:
    lines = [
        "# Latest & Complete Prompt Directory — PromptPins.in",
        "",
        f"Auto-synced directory of all **{len(prompts)} published AI photo editing prompts**, **{len(categories)} categories**, and **{len(collections)} collections** available with preview images, 1-click copy buttons, and English + Hindi guides on **[PromptPins.in](https://promptpins.in/)**.",
        "",
        "---",
        "",
        "## Newest 25 Prompts",
        "",
        "| # | Prompt Title | Updated |",
        "| :--- | :--- | :--- |",
    ]

    for idx, p in enumerate(prompts[:25], start=1):
        title = escape_md_cell(p["title"])
        date_str = p["lastmod"] or "—"
        lines.append(f"| {idx} | [{title}]({p['url']}) | {date_str} |")

    lines.extend([
        "",
        "---",
        "",
        "## Categories & Collections",
        "",
        "| Type | Name | Link |",
        "| :--- | :--- | :--- |",
    ])
    for col in collections:
        lines.append(f"| Collection | {escape_md_cell(col['title'])} | [Browse]({col['url']}) |")
    for cat in categories:
        lines.append(f"| Category | {escape_md_cell(cat['title'])} | [Browse]({cat['url']}) |")

    lines.extend([
        "",
        "---",
        "",
        f"## All Published Prompts ({len(prompts)} Total)",
        "",
    ])
    for idx, p in enumerate(prompts, start=1):
        title = escape_md_cell(p["title"])
        date_part = f" `({p['lastmod']})`" if p["lastmod"] else ""
        lines.append(f"{idx}. [{title}]({p['url']}){date_part}")

    lines.append("")
    return "\n".join(lines)


def update_readme(prompts):
    if not README_PATH.exists():
        return
    content = README_PATH.read_text(encoding="utf-8")

    # Update total prompt count badge dynamically
    content = re.sub(
        r"Free%20Prompts-\d+(?:%2B|\+)?%20Tested",
        f"Free%20Prompts-{len(prompts)}%20Tested",
        content,
    )

    latest_block_lines = [
        "<!-- LATEST_PROMPTS:START -->",
        f"Browse the newest **{min(10, len(prompts))}** of **{len(prompts)}** tested prompts (full catalog in [LATEST-PROMPTS.md](./LATEST-PROMPTS.md)):",
        "",
        "| Prompt | Updated |",
        "| :--- | :--- |",
    ]
    for p in prompts[:10]:
        latest_block_lines.append(
            f"| [{escape_md_cell(p['title'])}]({p['url']}) | {p['lastmod'] or '—'} |"
        )
    latest_block_lines.append("<!-- LATEST_PROMPTS:END -->")
    latest_block = "\n".join(latest_block_lines)

    pattern = re.compile(r"<!-- LATEST_PROMPTS:START -->.*?<!-- LATEST_PROMPTS:END -->", re.DOTALL)
    if pattern.search(content):
        content = pattern.sub(latest_block, content, count=1)

    README_PATH.write_text(content, encoding="utf-8")


def main() -> int:
    root = fetch_sitemap()
    prompts, categories, collections = extract_entries(root)
    if not prompts:
        raise RuntimeError("No prompt URLs found in sitemap.xml")

    LATEST_PATH.write_text(build_latest_md(prompts, categories, collections), encoding="utf-8")
    update_readme(prompts)
    print(f"Synced {len(prompts)} prompts, {len(categories)} categories, {len(collections)} collections.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
