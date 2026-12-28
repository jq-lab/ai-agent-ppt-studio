#!/usr/bin/env python3
"""
一键端到端构建流水线：
  1. 运行 scripts/build_html.py 生成离线单文件 60fps 动态 HTML PPT（dist/ + index.html）
  2. （可选 --with-chrome）调用 Headless Chrome 以 2x Retina 重抓背景底图与高精度 SVG 图表
  3. 运行 scripts/build_pptx.py 渲染 4 枚 8-bit 像素精灵 PNG + 10 枚循环数据动图 GIF，打包为原生可编辑 OOXML .pptx 并校验 XML 完整性

用法：
  python3 scripts/build_all.py                # 极速构建（复用 assets/ 静态底图与图表 + 实时重算全部 GIF 与 .pptx）
  python3 scripts/build_all.py --with-chrome  # 全链路构建（含 Headless Chrome 重抓 2x Retina 截图）
"""
from __future__ import annotations
import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
HTML_OUT = ROOT / "dist" / "02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技动态PPT.html"
QA_CACHE = ROOT / ".build_cache" / "qa_renders"


def find_chrome() -> str | None:
    for c in [
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
    ]:
        if c and Path(c).exists():
            return str(c)
    return None


def capture_with_chrome() -> None:
    chrome = find_chrome()
    if not chrome:
        raise RuntimeError("未找到 Google Chrome / Chromium，请省略 --with-chrome 使用默认极速模式。")
    QA_CACHE.mkdir(parents=True, exist_ok=True)
    url_base = "file://" + quote(str(HTML_OUT.resolve()), safe="/:")
    jobs = [
        ("m04.png", "?rec=1&snap=1#4"),
        ("m05.png", "?rec=1&snap=1#5"),
        ("m06.png", "?rec=1&snap=1#6"),
        ("m07.png", "?rec=1&snap=1#7"),
        ("mesh_dark_bg.png", "?rec=1&snap=1&bgonly=1#1"),
        ("halo_light_bg.png", "?rec=1&snap=1&bgonly=1#2"),
    ]
    print(f"[2/3] Capturing {len(jobs)} 2x Retina assets via Headless Chrome...")
    for fname, qs in jobs:
        subprocess.run([
            chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
            "--window-size=1280,720", "--force-device-scale-factor=2",
            "--hide-scrollbars", "--virtual-time-budget=900",
            f"--screenshot={QA_CACHE / fname}", url_base + qs,
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build AI Agent 2.0 HTML & native editable PPTX.")
    parser.add_argument("--with-chrome", action="store_true", help="Re-capture 2x Retina charts/backgrounds via Headless Chrome")
    args = parser.parse_args()

    print("[1/3] Building 60fps offline animated HTML PPT...")
    subprocess.run([sys.executable, str(ROOT / "scripts/build_html.py")], check=True)

    if args.with_chrome:
        capture_with_chrome()
    else:
        print("[2/3] Using bundled 2x Retina backgrounds & charts in assets/ (pass --with-chrome to re-capture).")

    print("[3/3] Generating 4 pixel sprites, 10 looping animated GIFs, and packaging native editable .pptx...")
    subprocess.run([sys.executable, str(ROOT / "scripts/build_pptx.py")], check=True)
    print("\nAll deliverables built & verified cleanly in dist/ and index.html!")


if __name__ == "__main__":
    main()
