#!/usr/bin/env python3
"""Validate SVG XML, Markdown references and raster-render all book figures."""
from __future__ import annotations
import hashlib
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOOK = ROOT / "book"
FIGURES = BOOK / "assets" / "figures"
OUTPUT = ROOT / "artifacts" / "svg-render"
REPORT = ROOT / "artifacts" / "svg-validation.json"
SVG_NS = "{http://www.w3.org/2000/svg}"

def validate_xml(path: Path) -> dict:
    raw = path.read_bytes()
    tree = ET.ElementTree(ET.fromstring(raw))
    root = tree.getroot()
    if root.tag != SVG_NS + "svg":
        raise ValueError("root element must be SVG namespace <svg>")
    if not root.get("viewBox"):
        raise ValueError("missing viewBox")
    try:
        values = [float(v) for v in re.split(r"[ ,]+", root.get("viewBox", "").strip())]
    except ValueError as exc:
        raise ValueError("viewBox must contain four numbers") from exc
    if len(values) != 4 or values[2] <= 0 or values[3] <= 0:
        raise ValueError("viewBox must be x y width height with positive dimensions")
    if not any(el.tag == SVG_NS + "title" and (el.text or "").strip() for el in root):
        raise ValueError("missing non-empty root <title>")
    visible_labels = [el for el in root.iter() if el.tag == SVG_NS + "text" and "".join(el.itertext()).strip()]
    if not visible_labels:
        raise ValueError("diagram has no visible text labels")
    drawable_count = sum(1 for el in root.iter() if el.tag in {
        SVG_NS + "rect", SVG_NS + "path", SVG_NS + "line", SVG_NS + "polygon",
        SVG_NS + "polyline", SVG_NS + "circle", SVG_NS + "ellipse"
    })
    if drawable_count < 2:
        raise ValueError("diagram has too few drawable elements")
    for el in root.iter():
        if el.tag != SVG_NS + "text":
            continue
        visible = "".join(el.itertext()).strip()
        if not visible:
            continue
        if re.fullmatch(r"(?:STAGE|PHASE|STEP|MODULE)\s*\d+", visible, re.IGNORECASE):
            raise ValueError(f"decorative sequence label must not appear in artwork: {visible}")
        if re.fullmatch(r"(?:第\s*\d+\s*章|图\s*\d+[-.]\d+|Technical illustration.*)", visible, re.IGNORECASE):
            raise ValueError(f"chapter/figure heading must stay in Markdown: {visible}")
        font_size = el.get("font-size", "")
        y = el.get("y", "")
        try:
            if float(font_size.replace("px", "")) >= 24 and float(y) <= 80:
                raise ValueError(f"visible heading-like text must stay in Markdown: {visible}")
        except ValueError as exc:
            if str(exc).startswith("visible heading-like text"):
                raise
    ids: set[str] = set()
    for el in root.iter():
        local = el.tag.rsplit("}", 1)[-1].lower()
        if local in {"script", "foreignobject", "iframe", "image", "audio", "video"}:
            raise ValueError(f"disallowed element: {local}")
        ident = el.get("id")
        if ident:
            if ident in ids:
                raise ValueError(f"duplicate id: {ident}")
            ids.add(ident)
        for key, value in el.attrib.items():
            attr = key.rsplit("}", 1)[-1].lower()
            if attr in {"href", "src"} and not value.startswith("#"):
                raise ValueError(f"external resource reference: {value[:100]}")
            if "url(" in value and not re.search(r"url\(\s*#[^)]+\s*\)", value):
                raise ValueError(f"external CSS URL: {value[:100]}")
    return {"path": str(path.relative_to(ROOT)), "bytes": len(raw),
            "sha256": hashlib.sha256(raw).hexdigest(), "ids": len(ids),
            "viewBox": root.get("viewBox")}

def main() -> int:
    files = sorted(FIGURES.rglob("*.svg"))
    chapters = sorted(BOOK.glob("part*/ch*.md"))
    if not files:
        print("ERROR: no SVG files found", file=sys.stderr)
        return 1
    errors: list[str] = []
    chapter_refs = 0
    for chapter in chapters:
        source = chapter.read_text(encoding="utf-8")
        if "```mermaid" in source:
            errors.append(f"{chapter.relative_to(ROOT)}: Mermaid block remains; replace with reviewed SVG")
        refs = re.findall(r"!\[[^\]]*\]\(([^)]+\.svg)\)", source)
        if not refs:
            errors.append(f"{chapter.relative_to(ROOT)}: no SVG image reference")
        for ref in refs:
            target = (chapter.parent / ref).resolve()
            if not target.is_file() or FIGURES.resolve() not in target.parents:
                errors.append(f"{chapter.relative_to(ROOT)}: missing/out-of-scope SVG reference: {ref}")
            else:
                chapter_refs += 1

    try:
        import cairosvg
    except ImportError:
        print("ERROR: CairoSVG is required: pip install cairosvg", file=sys.stderr)
        return 2

    OUTPUT.mkdir(parents=True, exist_ok=True)
    results = []
    for path in files:
        try:
            item = validate_xml(path)
            root = ET.parse(path).getroot()
            # Set inherited font on the root; CairoSVG handles this more consistently than CSS-only selectors.
            root.set("font-family", "Noto Sans CJK SC, Noto Sans SC, Microsoft YaHei, sans-serif")
            for style in root.iter(SVG_NS + "style"):
                css = style.text or ""
                style.text = re.sub(r"font-family\s*:\s*Noto Sans SC", "font-family:Noto Sans CJK SC,Noto Sans SC", css)
            png_path = OUTPUT / path.relative_to(FIGURES).with_suffix(".png")
            png_path.parent.mkdir(parents=True, exist_ok=True)
            png_bytes = cairosvg.svg2png(bytestring=ET.tostring(root, encoding="utf-8"),
                                         output_width=1200)
            png_path.write_bytes(png_bytes)
            if not png_bytes.startswith(b"\x89PNG\r\n\x1a\n") or len(png_bytes) < 500:
                raise ValueError("CairoSVG did not produce a valid PNG preview")
            item["rendered_png"] = str(png_path.relative_to(ROOT))
            item["png_bytes"] = len(png_bytes)
            results.append(item)
        except Exception as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")

    # Human-review index links each rasterized preview and its source SVG.
    index = ["<!doctype html><meta charset='utf-8'><title>Book SVG render review</title>",
             "<style>body{font:16px sans-serif;background:#f5f7fa;color:#183b56}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(360px,1fr));gap:16px;padding:20px}.card{background:white;padding:12px;border:1px solid #d8e0e8;border-radius:8px}.card img{width:100%;height:auto}.card a{margin-right:12px}</style>",
             f"<h1>SVG render review · {len(results)}/{len(files)} rendered</h1><main>"]
    for item in results:
        png = (ROOT / item["rendered_png"]).relative_to(OUTPUT).as_posix()
        src = Path(item["path"]).as_posix()
        index.append(f"<section class='card'><h3>{src}</h3><img src='{png}' alt='Rendered SVG preview'><p><a href='../../{src}'>SVG source</a><a href='{png}'>PNG preview</a></p></section>")
    index.append("</main>")
    (OUTPUT / "index.html").write_text("\n".join(index), encoding="utf-8")

    report = {"chapters": len(chapters), "chapter_svg_references": chapter_refs,
              "svg_files": len(files), "xml_and_render_passed": len(results),
              "failed": len(errors), "results": results, "errors": errors}
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Chapters: {len(chapters)} | SVG refs: {chapter_refs} | SVG files: {len(files)} | rendered: {len(results)} | errors: {len(errors)}")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("XML validation, Markdown reference checks and CairoSVG raster rendering passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
