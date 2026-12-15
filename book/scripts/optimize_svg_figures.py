#!/usr/bin/env python3
"""Split composite chapter SVGs into standalone figures and remove visible figure chrome."""
# Trigger CI normalization run for the complete 50-chapter illustration set.
from __future__ import annotations
import copy
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FIGURES = ROOT / "book" / "assets" / "figures"
SVG_NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG_NS)

def tag(name: str) -> str:
    return f"{{{SVG_NS}}}{name}"

def visible_text(node: ET.Element) -> str:
    return "".join(node.itertext()).strip()

def is_chrome(value: str) -> bool:
    s = re.sub(r"\s+", " ", value).strip()
    return bool(re.match(r"^(第\s*\d+\s*章|图\s*\d+\s*[-－.]?\s*\d*|图解\s*\d+|Technical illustration|SVG\s*1\.1|可缩放矢量图|(?:STAGE|PHASE|STEP|MODULE)\s*\d+)$", s, re.I))

def remove_number_badges(root: ET.Element) -> int:
    """Remove decorative white numeric badges, not semantic values in normal text."""
    removed = 0
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag != tag("text") or not visible_text(child).isdigit():
                continue
            if child.get("fill", "").lower() not in {"#fff", "#ffffff", "white"}:
                continue
            parent.remove(child)
            removed += 1
    return removed

def sanitize(root: ET.Element) -> int:
    removed = 0
    root.set("font-family", "Noto Sans CJK SC, Noto Sans SC, Microsoft YaHei, sans-serif")
    for style in root.iter(tag("style")):
        css = style.text or ""
        normalized = re.sub(r"font-family\s*:\s*Noto Sans SC", "font-family:Noto Sans CJK SC,Noto Sans SC", css)
        if normalized != css:
            style.text = normalized
            removed += 1
    for parent in list(root.iter()):
        for child in list(parent):
            if child.tag == tag("text"):
                value = visible_text(child)
                if not list(child) and child.text and len(value) >= 2 and value.startswith('"') and value.endswith('"'):
                    child.text = value[1:-1]
                    value = child.text.strip()
                    removed += 1
                try:
                    large_top_heading = float(child.get("font-size", "0").replace("px", "")) >= 24 and float(child.get("y", "9999")) <= 80
                except ValueError:
                    large_top_heading = False
                if is_chrome(value) or large_top_heading:
                    parent.remove(child)
                    removed += 1
    removed += remove_number_badges(root)
    title = root.find(tag("title"))
    if title is None:
        title = ET.Element(tag("title"))
        root.insert(0, title)
    title.text = "独立技术图解"
    title.set("id", "svg-title")
    desc = root.find(tag("desc"))
    if desc is None:
        desc = ET.Element(tag("desc"))
        root.insert(1, desc)
    desc.set("id", "svg-desc")
    if not (desc.text or "").strip():
        desc.text = "展示单一技术主题、组件关系或执行流程。"
    root.set("role", "img")
    root.set("aria-labelledby", f"{title.get('id', 'svg-title')} {desc.get('id', 'svg-desc')}")
    return removed

def rect_bounds(group: ET.Element):
    rects = list(group.iter(tag("rect")))
    if len(rects) < 2:
        return None
    ys, bottoms = [], []
    for rect in rects:
        try:
            y = float(rect.get("y", "0"))
            h = float(rect.get("height", "0"))
        except ValueError:
            continue
        ys.append(y)
        bottoms.append(y + h)
    if not ys:
        return None
    return min(ys), max(bottoms)

def split_overview(path: Path) -> int:
    tree = ET.parse(path)
    root = tree.getroot()
    defs = root.find(tag("defs"))
    groups = []
    for child in list(root):
        if child.tag != tag("g"):
            continue
        if not list(child.iter(tag("path"))):
            continue
        bounds = rect_bounds(child)
        if bounds:
            groups.append((child, bounds))
    if not groups:
        sanitize(root)
        tree.write(path, encoding="utf-8", xml_declaration=True)
        return 1

    chapter = re.search(r"ch(\d+)", path.parent.name)
    chapter_num = chapter.group(1) if chapter else "00"
    created = 0
    for index, (group, (min_y, max_y)) in enumerate(groups, start=1):
        # Older diagrams contain many nested translate(0, y) wrappers.
        # Sum every vertical translation in the subtree; using only the outer
        # group offset moves the actual artwork outside the generated viewBox.
        original_y = 0.0
        for node in group.iter():
            for match in re.finditer(r"translate\(\s*0(?:[, ]+)\s*(-?\d+(?:\.\d+)?)\s*\)", node.get("transform", "")):
                original_y += float(match.group(1))
        shift = 40.0 - (min_y + original_y)
        height = max(160, int(max_y - min_y + 80))
        out_root = ET.Element(tag("svg"), {
            "viewBox": f"0 0 960 {height}", "role": "img",
            "font-family": "'Noto Sans SC','Microsoft YaHei',sans-serif"
        })
        title = ET.SubElement(out_root, tag("title"), {"id": "svg-title"})
        title.text = "独立技术图解"
        desc = ET.SubElement(out_root, tag("desc"), {"id": "svg-desc"})
        desc.text = "展示一个独立的技术流程或组件关系。"
        out_root.set("aria-labelledby", "svg-title svg-desc")
        if defs is not None:
            out_root.append(copy.deepcopy(defs))
        ET.SubElement(out_root, tag("rect"), {
            "x": "0", "y": "0", "width": "960", "height": str(height),
            "rx": "16", "fill": "#f7f9fc"
        })
        wrapper = ET.SubElement(out_root, tag("g"), {"transform": f"translate(0 {shift:g})"})
        wrapper.append(copy.deepcopy(group))
        sanitize(out_root)
        out = path if index == 1 else path.with_name(path.stem.replace("-overview", f"-overview-{index}") + ".svg")
        ET.ElementTree(out_root).write(out, encoding="utf-8", xml_declaration=True)
        created += 1
    return created

def update_markdown(chapter: Path, image_paths: list[str]) -> bool:
    text = chapter.read_text(encoding="utf-8")
    relative = [Path(os.path.relpath(p, chapter.parent)).as_posix() for p in image_paths]
    number_match = re.search(r"ch(\d+)", chapter.stem)
    if not number_match:
        return False
    number = number_match.group(1)
    pattern = re.compile(r"(?:!\[[^\]]*\]\([^)]*fig-ch" + number + r"-overview(?:-\d+)?\.svg\)\s*)+")
    original = pattern.search(text)
    if not original:
        return False
    replacement = f"![独立技术图解]({relative[0]})"
    for p in relative[1:]:
        replacement += f"\n\n![独立技术图解]({p})"
    updated = text[:original.start()] + replacement + text[original.end():]
    if updated != text:
        chapter.write_text(updated, encoding="utf-8")
        return True
    return False

def main() -> None:
    split_count = 0
    cleaned_count = 0
    markdown_count = 0
    for overview in sorted(FIGURES.glob("ch*/fig-ch*-overview.svg")):
        split_count += split_overview(overview)
        chapter_file = next(iter((ROOT / "part01-agent-basics").glob("ch01.md")), None) if False else None
        chapter_dir = overview.parent.name
        number = re.search(r"ch(\d+)", chapter_dir).group(1)
        candidates = list((ROOT / "book").glob(f"part*/ch{int(number):02d}.md"))
        if not candidates:
            candidates = list((ROOT / "book").glob(f"part*/ch{int(number)}.md"))
        if candidates:
            new_paths = [overview] + sorted(overview.parent.glob(overview.stem.replace("-overview", "-overview-") + "*.svg"))
            if update_markdown(candidates[0], new_paths):
                markdown_count += 1

    for path in sorted(FIGURES.rglob("*.svg")):
        if "-overview-" in path.stem:
            continue
        tree = ET.parse(path)
        removed = sanitize(tree.getroot())
        if removed:
            tree.write(path, encoding="utf-8", xml_declaration=True)
            cleaned_count += 1

    print(f"Standalone overview diagrams written: {split_count}")
    print(f"Additional SVGs split out: {max(0, split_count - 50)}")
    print(f"SVG files cleaned: {cleaned_count}")
    print(f"Markdown chapters updated: {markdown_count}")

if __name__ == "__main__":
    main()
