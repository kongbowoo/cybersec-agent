#!/usr/bin/env python3
"""Validate and render book SVG assets using XML parsing and CairoSVG."""
from pathlib import Path
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[2]
FIGURES = ROOT / "book" / "assets" / "figures"
OUTPUT = ROOT / "artifacts" / "svg-render"
SVG_NS = "{http://www.w3.org/2000/svg}"

def main() -> int:
    files = sorted(FIGURES.rglob("*.svg"))
    if not files:
        print("ERROR: no SVG files found", file=sys.stderr)
        return 1
    errors = []
    OUTPUT.mkdir(parents=True, exist_ok=True)
    try:
        import cairosvg
    except ImportError:
        print("ERROR: install cairosvg to run raster render checks", file=sys.stderr)
        return 2

    rendered = 0
    chapters = sorted((ROOT / "book").glob("part*/ch*.md"))
    markdown_errors = []
    for chapter in chapters:
        source = chapter.read_text(encoding="utf-8")
        if "```mermaid" in source:
            markdown_errors.append(f"{chapter.relative_to(ROOT)}: Mermaid block remains")
        refs = re.findall(r"!\[[^\]]*\]\(([^)]+\.svg)\)", source)
        if not refs:
            markdown_errors.append(f"{chapter.relative_to(ROOT)}: no SVG image reference")
        for ref in refs:
            target = (chapter.parent / ref).resolve()
            if not target.is_file() or FIGURES.resolve() not in target.parents:
                markdown_errors.append(f"{chapter.relative_to(ROOT)}: missing or out-of-scope SVG reference {ref}")

    for path in files:
        rel = path.relative_to(ROOT)
        try:
            tree = ET.parse(path)
            root = tree.getroot()
            if root.tag != SVG_NS + "svg":
                raise ValueError("root element is not SVG namespace <svg>")
            if not root.get("viewBox"):
                raise ValueError("missing viewBox")
            if root.find(SVG_NS + "title") is None:
                raise ValueError("missing accessible <title>")
            # Make CJK font fallback deterministic in the raster preview environment.
            for element in root.iter():
                if element.tag == SVG_NS + "text":
                    element.set("font-family", "Noto Sans CJK SC, Noto Sans SC, Microsoft YaHei, sans-serif")
            for element in root.iter():
                local = element.tag.rsplit("}", 1)[-1].lower()
                if local in {"script", "foreignobject", "iframe", "image"}:
                    raise ValueError(f"disallowed element: {local}")
                for key, value in element.attrib.items():
                    if key.rsplit("}", 1)[-1].lower() in {"href", "src"}:
                        if not value.startswith("#"):
                            raise ValueError(f"external resource reference: {value}")
                    if "url(" in value and not re.search(r"url\(#[^)]+\)", value):
                        raise ValueError(f"external CSS URL: {value}")
            target = OUTPUT / rel.with_suffix(".png")
            target.parent.mkdir(parents=True, exist_ok=True)
            render_bytes = ET.tostring(root, encoding="utf-8", xml_declaration=True)
            cairosvg.svg2png(bytestring=render_bytes, write_to=str(target), output_width=1200)
            if not target.exists() or target.stat().st_size < 500:
                raise ValueError("rendered PNG is missing or unexpectedly small")
            rendered += 1
        except Exception as exc:
            errors.append(f"{rel}: {exc}")

    print(f"Chapters: {len(chapters)}; SVG files: {len(files)}; rendered PNGs: {rendered}")
    if markdown_errors:
        errors.extend(markdown_errors)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("XML validation and CairoSVG raster rendering passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
