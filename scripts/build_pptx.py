#!/usr/bin/env python3
"""
构建 V3 美学跃迁版 · 原生可编辑 OOXML PowerPoint (.pptx) 文件（含 10 枚循环数据动图 GIF + 8-bit 像素精灵 PNG + Blue Halo 蓝光光晕 + Apple Mesh 液态渐变 + TapNow 网点）：
《灵犀 AI Agent 2.0 · 2026 Q3 效能复盘（硬核科技版）.pptx》

与 V3 动态 HTML 1:1 严格对齐：
- 暗黑主轴（P01 / P03 / P06 / P08 / P11）：TapNow 圆点半调网点 + 苹果液态青蓝紫 Mesh 渐变底图 + 悬浮磨砂黑卡 + 薄荷青 #4BF2DF 高亮 + 巨号纯白数字与细竖线分割
- 亮色主轴（P02 / P04 / P05 / P07 / P09 / P10）：Blue Halo 冷雾白底 + 克莱因蓝→冰青柔光光晕 + 原生 DrawingML 蓝晕发光极黑核心卡 (.halo_card)
- 内嵌 4 枚 8-bit 像素精灵透明 PNG（小喇叭 + 暖黄/薄荷青/天空蓝 3 只智能体精灵）
- 内嵌 10 枚 2x 超采样循环科技数据动图 (.gif)，全部文字使用「Hiragino Sans GB」几何无衬线 100% 原生可编辑

输出：dist/02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技版.pptx
"""
from __future__ import annotations
import math
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"
QA_V3 = ROOT / ".build_cache" / "qa_renders"
MEDIA_DIR = ROOT / ".build_cache" / "pptx_media"
MEDIA_DIR.mkdir(parents=True, exist_ok=True)
OUT_PPTX = ROOT / "dist" / "02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技版.pptx"
OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)

def _pick_font(candidates: list[str]) -> str | None:
    for p in candidates:
        if Path(p).exists():
            return p
    return None

F_ZH = _pick_font([
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    "C:/Windows/Fonts/msyhbd.ttc",
])
F_MONO = _pick_font([
    "/System/Library/Fonts/Menlo.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    "C:/Windows/Fonts/consola.ttf",
])
F_NUM = _pick_font([
    "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf",
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "C:/Windows/Fonts/arialbd.ttf",
])


def get_font(path: str | None, size: int):
    if path:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            pass
    return ImageFont.load_default()


def save_gif(frames: list[Image.Image], path: Path, duration_ms: int = 55) -> None:
    pal_frames = [
        f.convert("RGB").quantize(colors=256, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
        for f in frames
    ]
    pal_frames[0].save(
        path, save_all=True, append_images=pal_frames[1:],
        duration=duration_ms, loop=0, optimize=True,
    )


# ==================== 1. 生成 4 枚超锐利 8-bit 像素精灵透明 PNG（致敬 TapNow！） ====================
def make_pixel_bot_png(path: Path, body_rgb: tuple[int, int, int], shade_rgb: tuple[int, int, int], eye_mode: str = "open", scale: int = 16) -> None:
    im = Image.new("RGBA", (11, 10), (0, 0, 0, 0))
    px = im.load()
    B = (*body_rgb, 255)
    S = (*shade_rgb, 255)
    K = (7, 10, 18, 255)
    W = (255, 255, 255, 255)

    def rect(x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                px[xx, yy] = c

    rect(5, 0, 1, 2, B)
    rect(3, 2, 5, 1, B)
    rect(2, 3, 7, 1, B)
    rect(1, 4, 9, 4, B)
    rect(0, 5, 1, 2, S)
    rect(10, 5, 1, 2, S)
    rect(1, 8, 2, 2, S)
    rect(4, 8, 3, 2, S)
    rect(8, 8, 2, 2, S)

    if eye_mode == "open":
        rect(3, 5, 2, 2, K); rect(7, 5, 2, 2, K)
        px[3, 5] = W; px[7, 5] = W
    elif eye_mode == "wink":
        rect(2, 5, 2, 2, K); px[2, 5] = W
        rect(7, 5, 2, 1, K); px[6, 6] = K
    elif eye_mode == "happy":
        for x0 in (2, 6):
            px[x0, 5] = K; px[x0 + 1, 4] = K; px[x0 + 2, 5] = K

    im.resize((11 * scale, 10 * scale), Image.Resampling.NEAREST).save(path, format="PNG")


def make_pixel_mega_png(path: Path, scale: int = 12) -> None:
    im = Image.new("RGBA", (14, 12), (0, 0, 0, 0))
    px = im.load()

    def rect(x, y, w, h, c):
        for yy in range(y, y + h):
            for xx in range(x, x + w):
                px[xx, yy] = c

    rect(8, 1, 2, 10, (56, 189, 248, 255))
    rect(6, 2, 2, 8, (56, 189, 248, 255))
    rect(4, 3, 2, 6, (14, 165, 233, 255))
    rect(1, 4, 3, 4, (2, 132, 199, 255))
    rect(3, 8, 2, 3, (56, 189, 248, 255))
    rect(11, 2, 1, 2, (75, 242, 223, 255))
    rect(12, 5, 2, 2, (75, 242, 223, 255))
    rect(11, 8, 1, 2, (75, 242, 223, 255))
    im.resize((14 * scale, 12 * scale), Image.Resampling.NEAREST).save(path, format="PNG")


make_pixel_bot_png(MEDIA_DIR / "px_bot_amber.png", (255, 209, 92), (245, 184, 46), "wink")
make_pixel_bot_png(MEDIA_DIR / "px_bot_mint.png", (75, 242, 223), (34, 211, 197), "open")
make_pixel_bot_png(MEDIA_DIR / "px_bot_cyan.png", (73, 182, 255), (33, 150, 243), "happy")
make_pixel_mega_png(MEDIA_DIR / "px_mega.png")

# ==================== 2. 生成 10 枚匹配 V3 色系的循环科技数据 GIF ====================
def make_speed_arrow_gif(path: Path, color_rgb: tuple[int, int, int], bg_rgb: tuple[int, int, int], w: int = 66, h: int = 22) -> None:
    S = 2
    W, H = w * S, h * S
    frames: list[Image.Image] = []
    n_frames = 16
    for fi in range(n_frames):
        phase = ((fi + 11) % n_frames) / n_frames * 6.0
        img = Image.new("RGB", (W, H), bg_rgb)
        dr = ImageDraw.Draw(img)
        seg_w, gap, skew = int(8.0 * S), int(4.2 * S), int(4.2 * S)
        y0, y1, x_start = int(4.0 * S), int((h - 4.0) * S), int(3 * S)
        for idx in range(4):
            d = min(abs(phase - idx), abs(phase - idx - 6.0), abs(phase - idx + 6.0))
            alpha = max(0.24, min(1.0, 1.0 - d * 0.42))
            col = tuple(int(bg_rgb[c] + (color_rgb[c] - bg_rgb[c]) * alpha) for c in range(3))
            x = x_start + idx * (seg_w + gap)
            dr.polygon([(x + skew, y0), (x + skew + seg_w, y0), (x + seg_w, y1), (x, y1)], fill=col)
        d_h = min(abs(phase - 4.2), abs(phase - 4.2 - 6.0), abs(phase - 4.2 + 6.0))
        ah = max(0.32, min(1.0, 1.0 - d_h * 0.38))
        hcol = tuple(int(bg_rgb[c] + (color_rgb[c] - bg_rgb[c]) * ah) for c in range(3))
        hx = x_start + 4 * (seg_w + gap) + int(2 * S)
        dr.polygon([(hx, int(2.2 * S)), (hx + int(10 * S), H // 2), (hx, int((h - 2.2) * S))], fill=hcol)
        frames.append(img.resize((w, h), Image.Resampling.LANCZOS))
    save_gif(frames, path, duration_ms=70)


def make_v1v2_sim_gif(path: Path, w: int = 1126, h: int = 190) -> None:
    S = 2
    W, H = w * S, h * S
    f_zh = get_font(F_ZH, 13 * S)
    f_sm = get_font(F_ZH, 11 * S)

    base = Image.new("RGB", (W, H), (5, 8, 20))
    bdr = ImageDraw.Draw(base)
    for gx in range(26 * S, W, 28 * S):
        for gy in range(22 * S, H, 28 * S):
            bdr.ellipse((gx - 2, gy - 2, gx + 2, gy + 2), fill=(22, 32, 58))

    y1, y2 = 44 * S, 143 * S
    bdr.line([(188 * S, 84 * S), (240 * S, y1)], fill=(140, 32, 62), width=int(2.6 * S))
    for dx in range(240 * S, 886 * S, 16 * S):
        bdr.line([(dx, y1), (min(dx + 9 * S, 886 * S), y1)], fill=(155, 36, 70), width=int(2.6 * S))
    bdr.text((196 * S, 18 * S), "旧版 1.0", fill=(255, 107, 143), font=f_sm)

    bdr.line([(188 * S, 108 * S), (240 * S, y2), (890 * S, y2)], fill=(36, 152, 150), width=3 * S)
    bdr.text((196 * S, 162 * S), "新版 2.0", fill=(75, 242, 223), font=f_sm)

    def rbox(dr, x, y, nw, nh, title, sub, stroke, fill, tcol=(255, 255, 255)):
        dr.rounded_rectangle(
            (x * S, y * S, (x + nw) * S, (y + nh) * S),
            radius=9 * S, fill=fill, outline=stroke, width=int(1.7 * S),
        )
        dr.text(((x + 12) * S, (y + 12) * S), title, fill=tcol, font=f_zh)
        dr.text(((x + 12) * S, (y + 34) * S), sub, fill=(168, 186, 216), font=f_sm)

    rbox(bdr, 14, 61, 174, 68, "用户发起复杂请求", "「我要退货 + 补开发票」", (0, 212, 255), (12, 23, 54))
    rbox(bdr, 266, 16, 214, 56, "全量调最贵大模型硬聊", "无工具 · 耗 ¥0.145/次", (255, 59, 107), (39, 13, 25), (253, 164, 175))
    rbox(bdr, 556, 16, 224, 56, "   查不到订单 / 容易瞎答", "错答率 6.4% · 无法办理", (255, 59, 107), (39, 13, 25), (253, 164, 175))
    cx, cy = 574 * S, 35 * S
    bdr.line([(cx - 5*S, cy - 5*S), (cx + 5*S, cy + 5*S)], fill=(255, 107, 143), width=int(2.2*S))
    bdr.line([(cx + 5*S, cy - 5*S), (cx - 5*S, cy + 5*S)], fill=(255, 107, 143), width=int(2.2*S))
    rbox(bdr, 862, 16, 248, 56, "结果：48.8% 被迫转人工", "排队等待久 · 算力白花", (190, 18, 60), (33, 10, 20), (254, 205, 211))

    rbox(bdr, 266, 115, 172, 56, "① 智能分流降本", "按难度配小/大模型", (0, 212, 255), (10, 30, 61))
    rbox(bdr, 470, 115, 174, 56, "② 翻查最新规则", "防瞎编 + 护栏兜底", (59, 107, 255), (14, 28, 74))
    rbox(bdr, 676, 115, 166, 56, "③ 调工具直接办", "自动退换 + 开票", (75, 242, 223), (10, 41, 42))
    rbox(bdr, 874, 115, 236, 56, "   75.4% 秒级独立搞定", "快 1 倍 · 只花 ¥0.085", (75, 242, 223), (11, 48, 47), (75, 242, 223))
    kx, ky = 892 * S, 134 * S
    bdr.line([(kx - 5*S, ky), (kx - 1*S, ky + 4.5*S), (kx + 6*S, ky - 4.5*S)], fill=(75, 242, 223), width=int(2.4*S))

    n_frames = 28
    frames: list[Image.Image] = []
    for fi in range(n_frames):
        t = ((fi + 18) % n_frames) / n_frames
        frame = base.copy()
        glow = Image.new("RGB", (W, H), (0, 0, 0))
        gdr = ImageDraw.Draw(glow)
        dots = []
        v1x = (240 + min(0.50, t * 0.9) * 610) * S
        gdr.ellipse((v1x - 9 * S, y1 - 9 * S, v1x + 9 * S, y1 + 9 * S), fill=(255, 59, 107))
        dots.append((v1x, y1, (255, 107, 143)))
        for k in range(4):
            lt = (t + k * 0.25) % 1.0
            px = (228 + lt * 646) * S
            col = (0, 212, 255) if lt < 0.35 else ((123, 124, 255) if lt < 0.68 else (75, 242, 223))
            gdr.ellipse((px - 8.5 * S, y2 - 8.5 * S, px + 8.5 * S, y2 + 8.5 * S), fill=col)
            dots.append((px, y2, col))
        glow = glow.filter(ImageFilter.GaussianBlur(radius=4 * S))
        frame = ImageChops.add(frame, glow)
        dr = ImageDraw.Draw(frame)
        for px, py, col in dots:
            dr.ellipse((px - 4.8 * S, py - 4.8 * S, px + 4.8 * S, py + 4.8 * S), fill=col)
            dr.ellipse((px - 2.0 * S, py - 2.0 * S, px + 2.0 * S, py + 2.0 * S), fill=(255, 255, 255))
        frames.append(frame.resize((w, h), Image.Resampling.LANCZOS))
    save_gif(frames, path, duration_ms=50)


def make_telemetry_wave_gif(path: Path, w: int = 540, h: int = 44) -> None:
    S = 2
    W, H = w * S, h * S
    f_mono = get_font(F_MONO, 10 * S)
    frames: list[Image.Image] = []
    n_frames = 24
    for fi in range(n_frames):
        phase = (fi / n_frames) * math.tau
        img = Image.new("RGB", (W, H), (5, 8, 20))
        dr = ImageDraw.Draw(img)
        dr.line([(0, H // 2 + 8), (W, H // 2 + 8)], fill=(24, 38, 68), width=S)
        pts = []
        for x in range(0, W + 1, 4):
            xf = x / S
            y = (H * 0.62) + math.sin(xf * 0.045 + phase) * (7.5 * S) * math.sin(xf * 0.012 + phase * 0.5) + math.cos(xf * 0.105 - phase) * (2.5 * S)
            pts.append((x, y))
        glow = Image.new("RGB", (W, H), (0, 0, 0))
        ImageDraw.Draw(glow).line(pts, fill=(75, 242, 223), width=5 * S)
        glow = glow.filter(ImageFilter.GaussianBlur(radius=3 * S))
        img = ImageChops.add(img, glow)
        dr = ImageDraw.Draw(img)
        dr.line(pts, fill=(75, 242, 223), width=int(2.2 * S))
        scan_idx = int(((fi + 16) % n_frames) / n_frames * (len(pts) - 1))
        sx, sy = pts[scan_idx]
        dr.ellipse((sx - 6 * S, sy - 6 * S, sx + 6 * S, sy + 6 * S), fill=(0, 212, 255))
        dr.ellipse((sx - 3 * S, sy - 3 * S, sx + 3 * S, sy + 3 * S), fill=(255, 255, 255))
        dr.text((14 * S, 5 * S), "LIVE LATENCY // TTFT 1.12s | P95 2.85s | SLA 99.96%", fill=(103, 232, 249), font=f_mono)
        frames.append(img.resize((w, h), Image.Resampling.LANCZOS))
    save_gif(frames, path, duration_ms=55)


def make_routing_flow_gif(path: Path, w: int = 684, h: int = 326) -> None:
    S = 2
    W, H = w * S, h * S
    f_zh = get_font(F_ZH, 13 * S)
    f_sm = get_font(F_ZH, 11 * S)

    def cubic(p0, p1, p2, p3, t):
        u = 1.0 - t
        return (
            u**3 * p0[0] + 3 * u**2 * t * p1[0] + 3 * u * t**2 * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u**2 * t * p1[1] + 3 * u * t**2 * p2[1] + t**3 * p3[1],
        )

    p_in0 = (130 * S, 163 * S)
    p_gate = (242 * S, 163 * S)
    lanes = [
        {"pts": ((392 * S, 143 * S), (442 * S, 143 * S), (446 * S, 58 * S), (496 * S, 58 * S)),
         "col": (0, 212, 255), "lbl": "68% 走小模型", "lpos": (404 * S, 36 * S)},
        {"pts": ((392 * S, 163 * S), (442 * S, 163 * S), (446 * S, 163 * S), (496 * S, 163 * S)),
         "col": (75, 242, 223), "lbl": "24% 缓存秒答", "lpos": (412 * S, 174 * S)},
        {"pts": ((392 * S, 183 * S), (442 * S, 183 * S), (446 * S, 268 * S), (496 * S, 268 * S)),
         "col": (142, 151, 255), "lbl": "32% 叫旗舰", "lpos": (410 * S, 244 * S)},
    ]

    base = Image.new("RGB", (W, H), (5, 8, 20))
    bdr = ImageDraw.Draw(base)
    for gx in range(22 * S, W, 28 * S):
        for gy in range(22 * S, H, 28 * S):
            bdr.ellipse((gx - 2, gy - 2, gx + 2, gy + 2), fill=(22, 32, 58))
    bdr.line([p_in0, p_gate], fill=(64, 92, 152), width=3 * S)
    for ln in lanes:
        curve = [cubic(*ln["pts"], i / 40) for i in range(41)]
        dim = tuple(int(6 + (ln["col"][c] - 6) * 0.38) for c in range(3))
        bdr.line(curve, fill=dim, width=3 * S)
        bdr.text(ln["lpos"], ln["lbl"], fill=ln["col"], font=f_sm)

    def draw_node(dr, x, y, nw, nh, title, sub, stroke, fill, extra=None):
        dr.rounded_rectangle(
            (x * S, y * S, (x + nw) * S, (y + nh) * S),
            radius=9 * S, fill=fill, outline=stroke, width=int(1.8 * S),
        )
        dr.text(((x + 12) * S, (y + 13) * S), title, fill=(255, 255, 255), font=f_zh)
        dr.text(((x + 12) * S, (y + 38) * S), sub, fill=(168, 186, 216), font=f_sm)
        if extra:
            dr.text(((x + 12) * S, (y + 62) * S), extra, fill=(75, 242, 223), font=f_sm)

    draw_node(bdr, 12, 128, 118, 70, "用户提问流", "540 万 / 季", (59, 107, 255), (14, 25, 56))
    draw_node(bdr, 242, 118, 150, 90, "智能分诊网关", "先判断题目难易", (0, 212, 255), (12, 33, 68), "把握<72%自动转人工")
    draw_node(bdr, 496, 25, 174, 66, "轻量小模型", "¥0.038/次 · 便宜快", (0, 212, 255), (10, 32, 59))
    draw_node(bdr, 496, 130, 174, 66, "高频答案缓存", "0毫秒直答 · 零算力", (75, 242, 223), (9, 41, 43))
    draw_node(bdr, 496, 235, 174, 66, "旗舰大模型", "¥0.184/次 · 攻难题", (142, 151, 255), (20, 26, 68))

    n_frames = 28
    p_defs = [(i / 18.0, (0 if i % 6 < 3 else (1 if i % 6 < 4 else 2))) for i in range(18)]
    frames: list[Image.Image] = []
    for fi in range(n_frames):
        dt = fi / n_frames
        frame = base.copy()
        glow = Image.new("RGB", (W, H), (0, 0, 0))
        gdr = ImageDraw.Draw(glow)
        dots = []
        for t0, lane_i in p_defs:
            t = (t0 + dt) % 1.0
            if t < 0.34:
                lt = t / 0.34
                px = p_in0[0] + (p_gate[0] - p_in0[0]) * lt
                py = p_in0[1]
                col = (224, 247, 255)
            else:
                lt = (t - 0.34) / 0.66
                px, py = cubic(*lanes[lane_i]["pts"], lt)
                col = lanes[lane_i]["col"]
            r = 5.5 * S
            gdr.ellipse((px - r * 1.5, py - r * 1.5, px + r * 1.5, py + r * 1.5), fill=col)
            dots.append((px, py, col))
        glow = glow.filter(ImageFilter.GaussianBlur(radius=4 * S))
        frame = ImageChops.add(frame, glow)
        dr = ImageDraw.Draw(frame)
        for px, py, col in dots:
            r = 4.2 * S
            dr.ellipse((px - r, py - r, px + r, py + r), fill=col)
            dr.ellipse((px - 1.8 * S, py - 1.8 * S, px + 1.8 * S, py + 1.8 * S), fill=(255, 255, 255))
        frames.append(frame.resize((w, h), Image.Resampling.LANCZOS))
    save_gif(frames, path, duration_ms=50)


def make_pptpro_curve_gif(path: Path, w: int = 1124, h: int = 166) -> None:
    S = 2
    W, H = w * S, h * S
    f_num = get_font(F_NUM, 13 * S)
    f_num_lg = get_font(F_NUM, 15 * S)

    col_tints = [(236, 241, 254), (233, 246, 253), (239, 239, 254), (231, 249, 245)]
    col_borders = [(204, 218, 252), (195, 229, 246), (209, 211, 252), (186, 238, 227)]
    gap = 16.0
    col_w = (w - 3 * gap) / 4.0

    def curve_pt(t: float) -> tuple[float, float]:
        return ((18 + t * (w - 38)) * S, (144 - 118 * (t ** 2.02)) * S)

    def curve_color(t: float) -> tuple[int, int, int]:
        if t < 0.52:
            k = t / 0.52
            return (int(17 + (0 - 17) * k), int(70 + (212 - 70) * k), 255)
        k = (t - 0.52) / 0.48
        return (int(0 + (5 - 0) * k), int(212 + (150 - 212) * k), int(255 + (105 - 255) * k))

    base = Image.new("RGB", (W, H), (255, 255, 255))
    bdr = ImageDraw.Draw(base)
    for ci in range(4):
        x0 = int(ci * (col_w + gap) * S)
        x1 = int((ci * (col_w + gap) + col_w) * S)
        bdr.rectangle((x0, 0, x1, H), fill=col_tints[ci])
        bdr.line([(x0, 0), (x0, H)], fill=col_borders[ci], width=S)
        bdr.line([(x1, 0), (x1, H)], fill=col_borders[ci], width=S)

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cpts = [curve_pt(i / 80) for i in range(81)]
    ImageDraw.Draw(overlay).polygon(cpts + [(cpts[-1][0], H), (cpts[0][0], H)], fill=(0, 212, 255, 24))
    base = Image.alpha_composite(base.convert("RGBA"), overlay).convert("RGB")
    bdr = ImageDraw.Draw(base)

    for i in range(len(cpts) - 1):
        bdr.line([cpts[i], cpts[i + 1]], fill=curve_color(i / (len(cpts) - 1)), width=int(4.8 * S))

    tip, prev = curve_pt(1.0), curve_pt(0.96)
    ang = math.atan2(tip[1] - prev[1], tip[0] - prev[0])
    L = 19 * S
    head_tip = (tip[0] + math.cos(ang) * 7 * S, tip[1] + math.sin(ang) * 7 * S)
    bdr.polygon([
        head_tip,
        (head_tip[0] + math.cos(ang + math.pi * 0.80) * L, head_tip[1] + math.sin(ang + math.pi * 0.80) * L),
        (head_tip[0] + math.cos(ang - math.pi * 0.80) * L, head_tip[1] + math.sin(ang - math.pi * 0.80) * L),
    ], fill=(5, 150, 105))

    nodes = [
        {"t": 0.110, "r": 15, "col": (17, 70, 255), "lbl": "P1"},
        {"t": 0.375, "r": 17, "col": (2, 132, 199), "lbl": "P2"},
        {"t": 0.640, "r": 19, "col": (79, 70, 229), "lbl": "P3"},
        {"t": 0.885, "r": 22, "col": (5, 150, 105), "lbl": "P4"},
    ]

    n_frames = 28
    frames: list[Image.Image] = []
    for fi in range(n_frames):
        comet_t = ((fi + 24) % n_frames) / n_frames
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        od = ImageDraw.Draw(ov)
        for k in range(14):
            tt = comet_t - k * 0.012
            if 0.0 <= tt <= 1.0:
                cx, cy = curve_pt(tt)
                rad = max(2, int((7.8 - k * 0.45) * S))
                od.ellipse((cx - rad, cy - rad, cx + rad, cy + rad), fill=(0, 212, 255, max(18, int(215 - k * 14))))
        cx, cy = curve_pt(comet_t)
        od.ellipse((cx - 5 * S, cy - 5 * S, cx + 5 * S, cy + 5 * S), fill=(255, 255, 255, 245))

        for nd in nodes:
            nx, ny = curve_pt(nd["t"])
            dist = min(abs(comet_t - nd["t"]), abs(comet_t - nd["t"] - 1), abs(comet_t - nd["t"] + 1))
            boost = max(0.0, 1.0 - dist * 6.5)
            hr = (nd["r"] + 7 + boost * 8) * S
            r, g, b = nd["col"]
            od.ellipse((nx - hr, ny - hr, nx + hr, ny + hr), fill=(r, g, b, int(44 + boost * 70)))
            rr = nd["r"] * S
            od.ellipse((nx - rr, ny - rr, nx + rr, ny + rr), fill=(r, g, b, 255), outline=(255, 255, 255, 255), width=int(2.6 * S))
            fnt = f_num_lg if nd["r"] >= 19 else f_num
            bbox = od.textbbox((0, 0), nd["lbl"], font=fnt)
            od.text((nx - (bbox[2] - bbox[0]) / 2, ny - (bbox[3] - bbox[1]) / 2 - 2 * S), nd["lbl"], fill=(255, 255, 255, 255), font=fnt)

        frames.append(Image.alpha_composite(base.convert("RGBA"), ov).convert("RGB").resize((w, h), Image.Resampling.LANCZOS))
    save_gif(frames, path, duration_ms=60)


print("Generating V3 pixel sprites + 10 Blue-Halo × Mesh × TapNow animated GIFs...")
make_v1v2_sim_gif(MEDIA_DIR / "anim_v1v2_sim.gif")
make_speed_arrow_gif(MEDIA_DIR / "anim_arrow_aqua_dark.gif", (0, 212, 255), (10, 16, 36))
make_speed_arrow_gif(MEDIA_DIR / "anim_arrow_mint_dark.gif", (75, 242, 223), (10, 16, 36))
make_speed_arrow_gif(MEDIA_DIR / "anim_arrow_iris_dark.gif", (142, 151, 255), (10, 16, 36))
make_speed_arrow_gif(MEDIA_DIR / "anim_arrow_aqua_halo.gif", (0, 212, 255), (9, 17, 44))
make_speed_arrow_gif(MEDIA_DIR / "anim_arrow_mint_halo.gif", (75, 242, 223), (9, 17, 44))
make_speed_arrow_gif(MEDIA_DIR / "anim_arrow_iris_halo.gif", (142, 151, 255), (9, 17, 44))
make_telemetry_wave_gif(MEDIA_DIR / "anim_wave_telemetry.gif")
make_routing_flow_gif(MEDIA_DIR / "anim_routing_flow.gif")
make_pptpro_curve_gif(MEDIA_DIR / "anim_pptpro_curve.gif")

# ==================== 3. 准备 V3 背景图与 2x Retina 图表裁剪（支持 Chrome 新抓取或直接复用 assets/） ====================
import shutil as _shutil
CROPS = {
    "chart_m4_leap.png": ("m04.png", (166, 728, 2394, 1276)),
    "chart_m5_donut.png": ("m05.png", (210, 526, 622, 958)),
    "chart_m6_ttft.png": ("m06.png", (260, 560, 600, 770)),
    "chart_m6_p95.png": ("m06.png", (826, 560, 1166, 770)),
    "chart_m7_trend.png": ("m07.png", (1152, 698, 2368, 1086)),
}
if (QA_V3 / "mesh_dark_bg.png").exists() and (QA_V3 / "m04.png").exists():
    Image.open(QA_V3 / "mesh_dark_bg.png").convert("RGB").save(MEDIA_DIR / "bg_mesh_dark.jpg", quality=92, optimize=True)
    Image.open(QA_V3 / "halo_light_bg.png").convert("RGB").save(MEDIA_DIR / "bg_halo_light.jpg", quality=92, optimize=True)
    for out_name, (src_name, box) in CROPS.items():
        Image.open(QA_V3 / src_name).crop(box).save(MEDIA_DIR / out_name, format="PNG", optimize=True)
else:
    for bg in ("bg_mesh_dark.jpg", "bg_halo_light.jpg"):
        _shutil.copy2(ASSETS_DIR / "backgrounds" / bg, MEDIA_DIR / bg)
    for out_name in CROPS:
        _shutil.copy2(ASSETS_DIR / "charts" / out_name, MEDIA_DIR / out_name)

# ==================== 4. OOXML SlideBuilder（新增原生 Blue Halo 蓝光发光阴影！） ====================
EMU = 9525
SLIDE_W = 1280 * EMU
SLIDE_H = 720 * EMU

C_VOID = "060810"
C_DARK_CARD = "0A1024"
C_HALO_CORE = "09112C"
C_DARK_LINE = "293758"
C_MIST = "EEF2F8"
C_WHITE = "FFFFFF"
C_PANEL = "E9EFF9"
C_BORDER = "D4DEEF"
C_INK = "090D1A"
C_INK2 = "3C4966"
C_MUTED = "6E7C99"
C_KLEIN = "1146FF"
C_AQUA = "00D4FF"
C_MINT = "4BF2DF"
C_MINT_D = "059669"
C_IRIS = "8E97FF"
C_AMBER = "FFD15C"
C_ROSE = "FF3B6B"
C_ROSE_D = "E11D48"


class SlideBuilder:
    def __init__(self, bg_hex: str = C_MIST, dark: bool = False, bg_media: str | None = None):
        self.bg_hex = bg_hex
        self.dark = dark
        self.shapes: list[str] = []
        self.rels: list[tuple[str, str, str]] = []
        self._id = 2
        if bg_media:
            self.picture(0, 0, 1280, 720, bg_media)

    def _next_id(self) -> int:
        i = self._id
        self._id += 1
        return i

    def add_rel(self, rel_type: str, target: str) -> str:
        rid = f"rId{len(self.rels) + 2}"
        self.rels.append((rid, rel_type, target))
        return rid

    def rect(self, x, y, w, h, fill=C_WHITE, border=None, border_pt=1.0, radius=True, alpha=None, dash=False, rad_val=4800, blue_halo=False):
        sid = self._next_id()
        prst = "roundRect" if radius else "rect"
        av = f'<a:avLst><a:gd name="adj" fmla="val {rad_val}"/></a:avLst>' if radius else "<a:avLst/>"
        if fill is None:
            fill_xml = "<a:noFill/>"
        else:
            alpha_xml = f'<a:alpha val="{int(alpha * 1000)}"/>' if alpha is not None else ""
            fill_xml = f'<a:solidFill><a:srgbClr val="{fill}">{alpha_xml}</a:srgbClr></a:solidFill>'
        if border:
            dash_xml = '<a:prstDash val="dash"/>' if dash else ""
            ln_xml = f'<a:ln w="{int(border_pt * 12700)}"><a:solidFill><a:srgbClr val="{border}"/></a:solidFill>{dash_xml}</a:ln>'
        else:
            ln_xml = '<a:ln><a:noFill/></a:ln>'
        eff_xml = ""
        if blue_halo:
            eff_xml = '''<a:effectLst>
              <a:outerShdw blurRad="304800" dist="50800" dir="5400000" algn="ctr" rotWithShape="0">
                <a:srgbClr val="1146FF"><a:alpha val="48000"/></a:srgbClr>
              </a:outerShdw>
              <a:glow rad="152400"><a:srgbClr val="00D4FF"><a:alpha val="32000"/></a:srgbClr></a:glow>
            </a:effectLst>'''
        self.shapes.append(f'''
        <p:sp>
          <p:nvSpPr><p:cNvPr id="{sid}" name="Shape{sid}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>
          <p:spPr>
            <a:xfrm><a:off x="{int(x*EMU)}" y="{int(y*EMU)}"/><a:ext cx="{int(w*EMU)}" cy="{int(h*EMU)}"/></a:xfrm>
            <a:prstGeom prst="{prst}">{av}</a:prstGeom>
            {fill_xml}{ln_xml}{eff_xml}
          </p:spPr>
          <p:txBody><a:bodyPr/><a:lstStyle/><a:p/></p:txBody>
        </p:sp>''')

    def card(self, x, y, w, h, top_accent=None, fill=None, border=None, border_pt=0.95, alpha=None):
        if fill is None:
            fill = C_DARK_CARD if self.dark else C_WHITE
        if border is None:
            border = C_DARK_LINE if self.dark else C_BORDER
        if alpha is None and self.dark:
            alpha = 86
        self.rect(x, y, w, h, fill=fill, border=border, border_pt=border_pt, radius=True, alpha=alpha)
        if top_accent:
            self.rect(x + 6, y, w - 12, 3.2, fill=top_accent, border=None, radius=False)

    def halo_card(self, x, y, w, h, border="2E68FF"):
        """图1 招牌：极黑蓝核 + 克莱因蓝→冰青光晕卡片"""
        self.rect(x, y, w, h, fill=C_HALO_CORE, border=border, border_pt=1.2, radius=True, rad_val=5500, blue_halo=True)

    def text(self, x, y, w, h, lines, align="l", valign="t", margin=(0, 0, 0, 0)):
        sid = self._next_id()
        ml, mt, mr, mb = [int(v * EMU) for v in margin]
        anchor = {"t": "t", "c": "ctr", "b": "b"}[valign]
        al = {"l": "l", "c": "ctr", "r": "r"}[align]
        p_xml = []
        for item in lines:
            if isinstance(item, str):
                item = {"t": item}
            runs = item.get("runs") or [item]
            sp_after = int(item.get("sp", 0) * 100)
            ln_spc = item.get("lh")
            ppr_inner = ""
            if ln_spc:
                ppr_inner += f'<a:lnSpc><a:spcPct val="{int(ln_spc * 1000)}"/></a:lnSpc>'
            if sp_after:
                ppr_inner += f'<a:spcAft><a:spcPts val="{sp_after}"/></a:spcAft>'
            r_xml = []
            for r in runs:
                sz = int(r.get("sz", 13) * 100)
                b = ' b="1"' if r.get("b") else ""
                strike = ' strike="sngStrike"' if r.get("strike") else ""
                c = r.get("c", C_WHITE if self.dark else C_INK)
                font = r.get("f", "Hiragino Sans GB")
                txt = escape(str(r.get("t", "")))
                r_xml.append(
                    f'<a:r><a:rPr lang="zh-CN" sz="{sz}"{b}{strike} dirty="0">'
                    f'<a:solidFill><a:srgbClr val="{c}"/></a:solidFill>'
                    f'<a:latin typeface="{font}"/><a:ea typeface="{font}"/>'
                    f'</a:rPr><a:t>{txt}</a:t></a:r>'
                )
            p_xml.append(f'<a:p><a:pPr algn="{al}">{ppr_inner}</a:pPr>{"".join(r_xml)}</a:p>')
        self.shapes.append(f'''
        <p:sp>
          <p:nvSpPr><p:cNvPr id="{sid}" name="Text{sid}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>
          <p:spPr>
            <a:xfrm><a:off x="{int(x*EMU)}" y="{int(y*EMU)}"/><a:ext cx="{int(w*EMU)}" cy="{int(h*EMU)}"/></a:xfrm>
            <a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/>
          </p:spPr>
          <p:txBody>
            <a:bodyPr wrap="square" lIns="{ml}" tIns="{mt}" rIns="{mr}" bIns="{mb}" anchor="{anchor}"/>
            <a:lstStyle/>
            {"".join(p_xml)}
          </p:txBody>
        </p:sp>''')

    def pill(self, x, y, w, h, label, bg="E6EEFF", fg=C_KLEIN, sz=9.6, border=None, rad_val=45000):
        self.rect(x, y, w, h, fill=bg, border=border, border_pt=0.8, radius=True, rad_val=rad_val)
        self.text(x, y, w, h, [{"t": label, "sz": sz, "b": True, "c": fg}], align="c", valign="c")

    def picture(self, x, y, w, h, media_name: str):
        sid = self._next_id()
        rid = self.add_rel("http://schemas.openxmlformats.org/officeDocument/2006/relationships/image", f"../media/{media_name}")
        self.shapes.append(f'''
        <p:pic>
          <p:nvPicPr><p:cNvPr id="{sid}" name="{media_name}"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>
          <p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>
          <p:spPr>
            <a:xfrm><a:off x="{int(x*EMU)}" y="{int(y*EMU)}"/><a:ext cx="{int(w*EMU)}" cy="{int(h*EMU)}"/></a:xfrm>
            <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
          </p:spPr>
        </p:pic>''')

    def header(self, eyebrow: str, title_runs: list[dict], pg: str):
        ey_c = C_MINT if self.dark else C_KLEIN
        self.rect(56, 42, 14, 2.4, fill=ey_c, radius=True)
        self.text(78, 34, 700, 18, [{"t": eyebrow, "sz": 9.8, "b": True, "c": ey_c, "f": "Menlo"}])
        self.text(56, 55, 1084, 42, [{"runs": title_runs}])
        pg_bg = "1C2540" if self.dark else "E2EAFA"
        pg_fg = "CBD5E1" if self.dark else C_INK2
        self.pill(1152, 62, 72, 26, pg, bg=pg_bg, fg=pg_fg, sz=9.8, rad_val=45000)
        self.rect(56, 104, 1168, 1.0, fill="2A3656" if self.dark else "D2DCF2", radius=False)

    def to_xml(self) -> str:
        return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
       xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
       xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgPr><a:solidFill><a:srgbClr val="{self.bg_hex}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
      {"".join(self.shapes)}
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sld>'''

    def rels_xml(self) -> str:
        items = [
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>'
        ]
        for rid, rtype, target in self.rels:
            items.append(f'<Relationship Id="{rid}" Type="{rtype}" Target="{target}"/>')
        return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{"".join(items)}</Relationships>'''


slides: list[SlideBuilder] = []

# ==================== P01 TapNow 像素精灵 × 苹果流光 × Blue Halo 封面 ====================
s1 = SlideBuilder(bg_hex=C_VOID, dark=True, bg_media="bg_mesh_dark.jpg")
s1.text(60, 38, 420, 22, [{"runs": [
    {"t": "NEXUS AGENT ", "sz": 11, "b": True, "c": "E2E8F0", "f": "Menlo"},
    {"t": "// 2026 Q3 REVIEW", "sz": 11, "b": True, "c": C_MINT, "f": "Menlo"},
]}])
s1.text(1040, 38, 180, 22, [{"t": "●●●  灵犀 AI Lab", "sz": 11.5, "b": True, "c": C_WHITE}], align="r")

# Left title + pixel megaphone + frosted glass pill
s1.picture(60, 198, 44, 38, "px_mega.png")
s1.text(114, 190, 560, 56, [{"t": "灵犀 AI Agent 2.0", "sz": 36, "b": True, "c": C_WHITE}])
s1.text(60, 250, 646, 56, [{"runs": [
    {"t": "2026 Q3 ", "sz": 36, "b": True, "c": C_MINT},
    {"t": "升级", "sz": 36, "b": True, "c": "64B5FF"},
    {"t": "效能复盘", "sz": 36, "b": True, "c": C_WHITE},
]}])
s1.text(60, 324, 612, 64, [{"runs": [
    {"t": "从「只会干聊的 1.0 问答机器人」，进化为", "sz": 12.6, "c": "C2D0E8"},
    {"t": "能查单、办退换、会省钱", "sz": 12.6, "b": True, "c": C_MINT},
    {"t": "的 2.0 智能体——一页看懂升级突破、财务回报与 Q4 降本增效规划。", "sz": 12.6, "c": "C2D0E8"},
], "lh": 152}])
s1.pill(60, 412, 330, 36, "2026.07 – 09 · 540 万次对话实证  →", bg="232C46", fg=C_WHITE, sz=11.0, border="5B6D99", rad_val=45000)

# Right TapNow showcase: 3 adorable 8-bit pixel AI bots peeking above Blue-Halo frosted card!
s1.halo_card(722, 270, 498, 152, border="3B6BFF")
s1.picture(844, 214, 62, 56, "px_bot_amber.png")
s1.picture(932, 204, 74, 67, "px_bot_mint.png")
s1.picture(1030, 214, 62, 56, "px_bot_cyan.png")
s1.text(742, 292, 458, 114, [
    {"runs": [{"t": "灵犀 AI Agent 2.0", "sz": 12.6, "b": True, "c": C_MINT}, {"t": " 本季度覆盖全站 5 大高频客服场景。", "sz": 12.6, "c": "E2E8F0"}], "sp": 5},
    {"runs": [{"t": "通过 ", "sz": 12.6, "c": "E2E8F0"}, {"t": "12 把业务工具", "sz": 12.6, "b": True, "c": C_AQUA}, {"t": " 与 ", "sz": 12.6, "c": "E2E8F0"}, {"t": "大小模型智能分流", "sz": 12.6, "b": True, "c": C_MINT}, {"t": "，", "sz": 12.6, "c": "E2E8F0"}], "sp": 5},
    {"runs": [{"t": "实花 ¥96.4 万直接省回 ", "sz": 12.6, "c": "E2E8F0"}, {"t": "¥427.8 万人工成本", "sz": 12.6, "b": True, "c": C_MINT}, {"t": "，", "sz": 12.6, "c": "E2E8F0"}], "sp": 5},
    {"t": "真正跑通「答得准 × 回得快 × 省算力」商业闭环。", "sz": 12.6, "c": "E2E8F0"},
], align="c")

# Bottom TapNow monumental white numerals + vertical hairline dividers + mint captions!
s1.rect(60, 558, 1160, 1.0, fill="36456A", radius=False)
megas = [("75.4%", "每 4 单 AI 搞定 3 单"), ("1.6%", "胡说错答率暴降 75%"), ("8分5", "单次服务成本直降 41%"), ("1 : 4.44", "花 1 块省回 4.44 块")]
for i, (big, cap) in enumerate(megas):
    x = 60 + i * 290
    if i > 0:
        s1.rect(x, 580, 1.0, 74, fill="465884", radius=False)
    s1.text(x + 10, 576, 270, 50, [{"t": big, "sz": 37, "b": True, "c": C_WHITE, "f": "DIN Alternate" if i != 2 else "Hiragino Sans GB"}], align="c")
    s1.text(x + 10, 632, 270, 22, [{"t": cap, "sz": 11.4, "b": True, "c": C_MINT}], align="c")
slides.append(s1)

# ==================== P02 目录（Blue Halo 冷雾白 × 对角蓝晕黑卡） ====================
s2 = SlideBuilder(bg_hex=C_MIST, dark=False, bg_media="bg_halo_light.jpg")
s2.header("02 / CONTENTS", [
    {"t": "汇报脉络：", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "先看升级突破与回报", "sz": 21.5, "b": True, "c": C_KLEIN},
    {"t": "，再看场景走势与 Q4 降本规划", "sz": 21.5, "b": True, "c": C_INK},
], "02 / 11")
toc = [
    ("01", "P03 – P04", "架构突破与核心成绩", "直观对比 1.0 卡壳痛点与 2.0 三大突破，用白话看懂 5 项核心指标跃迁", True),
    ("02", "P05 – P06", "财务账本与响应速度", "¥96.4 万怎么撬动 ¥427.8 万人工节省（1:4.44），以及响应速度如何砍半", False),
    ("03", "P07 – P08", "场景逐月对比与省钱引擎", "点选退换货/物流/客诉横向对比 4 个月走势，拆解「看题分班」省 38% 算力", False),
    ("04", "P09 – P11", "问题真相与 Q4 降本增效规划", "把错答谜题亮在明面上，明确 Q4 冲刺单次 6 分 5 与回报 1:5.5+ 的拍板路线", True),
]
for idx, (num, pg, tit, desc, is_halo) in enumerate(toc):
    col, row = idx % 2, idx // 2
    x = 56 + col * 596
    y = 132 + row * 276
    if is_halo:
        s2.halo_card(x, y, 572, 252, border="2B6AFF")
        s2.pill(x + 28, y + 28, 52, 52, num, bg=C_MINT, fg="041A18", sz=18, rad_val=20000)
        s2.pill(x + 452, y + 40, 92, 28, pg, bg="1A2A52", fg=C_MINT, sz=10.2, rad_val=45000)
        s2.text(x + 28, y + 124, 512, 34, [{"t": tit, "sz": 19, "b": True, "c": C_WHITE}])
        s2.text(x + 28, y + 168, 512, 56, [{"t": desc, "sz": 12.6, "c": "BDD0EC", "lh": 148}])
    else:
        s2.card(x, y, 572, 252)
        s2.pill(x + 28, y + 28, 52, 52, num, bg=C_KLEIN, fg=C_WHITE, sz=18, rad_val=20000)
        s2.pill(x + 452, y + 40, 92, 28, pg, bg="E7EEFF", fg=C_KLEIN, sz=10.2, rad_val=45000)
        s2.text(x + 28, y + 124, 512, 34, [{"t": tit, "sz": 19, "b": True, "c": C_INK}])
        s2.text(x + 28, y + 168, 512, 56, [{"t": desc, "sz": 12.6, "c": C_INK2, "lh": 148}])
slides.append(s2)

# ==================== P03 暗黑 TapNow 网点 + 像素精灵 + 实时 V1/V2 对照 GIF ====================
s3 = SlideBuilder(bg_hex=C_VOID, dark=True, bg_media="bg_mesh_dark.jpg")
s3.header("03 / V1.0 VS V2.0 BREAKTHROUGH", [
    {"t": "升级突破：从「只会干聊的 1.0」进化为", "sz": 21.5, "b": True, "c": C_WHITE},
    {"t": "「能动手办事、会省钱的 2.0」", "sz": 21.5, "b": True, "c": C_MINT},
], "03 / 11")

s3.rect(56, 122, 1168, 252, fill="060A18", border="1E5AFF", border_pt=1.1, radius=True, blue_halo=True)
s3.text(76, 136, 780, 24, [{"t": "⚡ 实时模拟演示：当用户说「我要退货并补开发票」时，1.0 与 2.0 到底差在哪？", "sz": 12.4, "b": True, "c": C_WHITE}])
s3.pill(1042, 134, 162, 25, "一眼看懂 3 大架构突破", bg="0F3335", fg=C_MINT, sz=9.4, rad_val=45000)
s3.picture(77, 169, 1126, 190, "anim_v1v2_sim.gif")

bps = [
    ("px_bot_amber.png", "突破 01 · 从干聊到干活", "12 把业务工具", "162C66", "93B8FF", C_KLEIN, "anim_arrow_aqua_dark.gif",
     "1.0 痛点：", "查不了订单、办不了退货，一半人卡死只能转人工",
     "2.0 突破：", "打通查单、退换、开票等 12 个系统接口，AI 直接替用户把事办完", "11204C", "3159B8", "7CC4FF",
     "独立搞定率跃迁", "51.2% → 75.4%"),
    ("px_bot_mint.png", "突破 02 · 不再瞎编乱答", "先查手册再答", "0E3336", C_MINT, C_MINT, "anim_arrow_mint_dark.gif",
     "1.0 痛点：", "遇到新规则爱自由发挥，每 100 单有 6.4 单胡说八道",
     "2.0 突破：", "回答前精准翻查最新规则，把握不足 72% 自动闭嘴转人工兜底", "0B2B2E", "1E6E6B", C_MINT,
     "胡说错答率暴降", "6.4% → 1.6%"),
    ("px_bot_cyan.png", "突破 03 · 不再杀鸡用牛刀", "看题分班省钱", "0D2C45", "67E8F9", C_AQUA, "anim_arrow_iris_dark.gif",
     "1.0 痛点：", "问个快递单号也调最贵的大模型，聊一次花 1 毛 4 分 5",
     "2.0 突破：", "68% 简单题交廉价小模型，24% 常见题缓存秒答，难题才叫旗舰", "0B2542", "1E699C", C_AQUA,
     "单次对话成本直降", "¥0.145 → ¥0.085"),
]
for i, (bot_p, tit, bdg, pbg, pfg, acc, gif_n, ok, ot, nk, nt, nbg, nbd, nc, rlbl, rval) in enumerate(bps):
    x = 56 + i * 395
    s3.card(x, 392, 378, 284, top_accent=acc)
    s3.picture(x + 15, 405, 28, 25, bot_p)
    s3.text(x + 48, 409, 212, 22, [{"t": tit, "sz": 11.4, "b": True, "c": C_WHITE}])
    s3.pill(x + 262, 406, 98, 24, bdg, bg=pbg, fg=pfg, sz=8.8, rad_val=45000)

    s3.rect(x + 18, 444, 342, 60, fill="2A101D", border="7D223E", radius=True)
    s3.text(x + 28, 452, 322, 46, [{"runs": [{"t": ok, "sz": 11.0, "b": True, "c": "FF6B8F"}, {"t": ot, "sz": 11.0, "c": "FECDD3"}], "lh": 136}])

    s3.picture(x + 156, 514, 66, 22, gif_n)

    s3.rect(x + 18, 544, 342, 74, fill=nbg, border=nbd, radius=True)
    s3.text(x + 28, 554, 322, 56, [{"runs": [{"t": nk, "sz": 11.2, "b": True, "c": nc}, {"t": nt, "sz": 11.2, "c": "EFF6FF"}], "lh": 138}])

    s3.rect(x + 18, 630, 342, 1.0, fill="263454", radius=False)
    s3.text(x + 18, 640, 146, 22, [{"t": rlbl, "sz": 11, "c": "9FB0CC"}])
    s3.text(x + 160, 638, 200, 26, [{"t": rval, "sz": 15, "b": True, "c": nc, "f": "DIN Alternate"}], align="r")
slides.append(s3)

# ==================== P04 核心成果（Blue Halo 蓝晕黑卡 × 5 行跃迁哑铃滑轨） ====================
s4 = SlideBuilder(bg_hex=C_MIST, dark=False, bg_media="bg_halo_light.jpg")
s4.header("04 / BEFORE VS AFTER RESULTS", [
    {"t": "核心成果：", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "每 4 单解决 3 单", "sz": 21.5, "b": True, "c": C_KLEIN},
    {"t": "、错答降 75%、单次成本只要 ", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "8 分 5", "sz": 21.5, "b": True, "c": C_MINT_D},
], "04 / 11")

k4 = [
    ("独立解决率", "越高越好 ↑ +24.2%", "0E334D", "67E8F9", "51.2%", "75.4%", C_AQUA, "anim_arrow_aqua_halo.gif", "每 4 个顾客找客服，3 个由 AI 直接搞定，不用排队等人工"),
    ("胡说错答率（幻觉率）", "越低越好 ↓ -75%", "0E3638", C_MINT, "6.4%", "1.6%", C_MINT, "anim_arrow_mint_halo.gif", "每 100 次回复从错 6.4 次压到仅错 1.6 次，远优于 3% 红线"),
    ("单次服务成本", "越低越好 ↓ -41%", "382F16", C_AMBER, "¥0.145", "¥0.085", C_AMBER, "anim_arrow_iris_halo.gif", "AI 聊一单只花 8 分 5 厘，比人工坐席（¥3.10/单）便宜 36 倍"),
]
for i, (lbl, bdg, pbg, pfg, oldv, newv, nc, gif_n, plain) in enumerate(k4):
    x = 56 + i * 395
    s4.halo_card(x, 122, 378, 166, border="2B64FF")
    s4.text(x + 20, 138, 206, 22, [{"t": lbl, "sz": 12.6, "b": True, "c": C_WHITE}])
    s4.pill(x + 228, 136, 130, 24, bdg, bg=pbg, fg=pfg, sz=9.4, rad_val=45000)

    s4.text(x + 20, 178, 76, 26, [{"t": oldv, "sz": 16, "c": "7C8FB2", "strike": True, "f": "DIN Alternate"}])
    s4.picture(x + 94, 180, 66, 22, gif_n)
    s4.text(x + 170, 168, 190, 44, [{"t": newv, "sz": 32, "b": True, "c": nc, "f": "DIN Alternate"}])

    s4.rect(x + 20, 224, 338, 1.0, fill="273966", radius=False)
    s4.text(x + 20, 234, 338, 44, [{"runs": [{"t": "人话解读：", "sz": 10.6, "b": True, "c": C_WHITE}, {"t": plain, "sz": 10.6, "c": "CBD5E1"}], "lh": 136}])

s4.card(56, 306, 1168, 370)
s4.text(78, 322, 760, 24, [{"t": "升级前后全景对比：旧版 1.0（灰点）⟶ 新版 2.0（彩点），全部大幅越过 Q3 目标线", "sz": 13.2, "b": True, "c": C_INK}])
s4.text(850, 324, 354, 20, [{"runs": [
    {"t": "● ", "sz": 10.2, "c": "94A3B8"}, {"t": "升级前 (1.0)   ", "sz": 10.2, "c": C_INK2},
    {"t": "● ", "sz": 10.2, "c": C_KLEIN}, {"t": "升级后 (2.0)   ", "sz": 10.2, "c": C_INK2},
    {"t": "━ ", "sz": 10.2, "c": C_MINT_D}, {"t": "Q3 达标线", "sz": 10.2, "c": C_INK2},
]}], align="r")
s4.picture(84, 372, 1112, 274, "chart_m4_leap.png")
slides.append(s4)

# ==================== P05 财务账本（Blue Halo 亮色画布 + 极黑蓝晕 ROI 巨号卡） ====================
s5 = SlideBuilder(bg_hex=C_MIST, dark=False, bg_media="bg_halo_light.jpg")
s5.header("05 / FINANCIAL RETURN", [
    {"t": "财务账本：实花 ", "sz": 20.5, "b": True, "c": C_INK},
    {"t": "¥96.4 万", "sz": 20.5, "b": True, "c": C_KLEIN},
    {"t": "，直接省回 ", "sz": 20.5, "b": True, "c": C_INK},
    {"t": "¥427.8 万", "sz": 20.5, "b": True, "c": C_MINT_D},
    {"t": " 人工费（花 1 块赚 4.44 块）", "sz": 20.5, "b": True, "c": C_INK},
], "05 / 11")

s5.card(56, 122, 536, 554)
s5.text(80, 142, 488, 24, [{"t": "花在哪了？近一半在 AI 算力，全程没超预算", "sz": 14.5, "b": True, "c": C_INK}])
s5.text(80, 170, 488, 20, [{"t": "Q3 预算 ¥100 万，实际仅花 ¥96.4 万，还省下 ¥3.6 万", "sz": 11.2, "c": C_MUTED}])
s5.picture(86, 256, 206, 216, "chart_m5_donut.png")

for i, (t, s, c) in enumerate([
    ("● AI 模型推理算力", "¥45.75 万 (47.5%) · 540 万次对话费", C_KLEIN),
    ("● 知识库与工具对接", "¥23.15 万 (24.0%) · 12 个业务系统", "0284C7"),
    ("● 质检评测与标注", "¥18.50 万 (19.2%) · 确保答得准", "5B5CE6"),
    ("● 安全护栏与监控", "¥9.00 万 (9.3%) · 防止错答越权", "64748B"),
]):
    yy = 250 + i * 62
    s5.text(312, yy, 266, 20, [{"t": t, "sz": 12.2, "b": True, "c": c}])
    s5.text(324, yy + 22, 254, 20, [{"t": s, "sz": 10.6, "c": C_MUTED}])

s5.rect(80, 560, 488, 1.0, fill=C_BORDER, radius=False)
s5.rect(80, 578, 236, 74, fill=C_PANEL, radius=True)
s5.text(98, 590, 200, 18, [{"t": "Q3 总预算", "sz": 10.5, "c": C_MUTED}])
s5.text(98, 610, 200, 32, [{"t": "¥100.0 万", "sz": 22, "b": True, "c": C_INK, "f": "DIN Alternate"}])

s5.rect(332, 578, 236, 74, fill="E6F9F3", radius=True)
s5.text(350, 590, 200, 18, [{"t": "精准控本结余", "sz": 10.5, "c": C_MUTED}])
s5.text(350, 610, 200, 32, [{"t": "省 ¥3.6 万", "sz": 22, "b": True, "c": C_MINT_D}])

s5.card(614, 122, 610, 554)
s5.text(640, 142, 556, 24, [{"t": "赚回多少？投入 1 份，直接省回 4.44 份人工成本", "sz": 14.5, "b": True, "c": C_INK}])
s5.text(640, 170, 556, 20, [{"t": "直观长度对比：每一条的长度按真实金额比例缩放", "sz": 11.2, "c": C_MUTED}])

s5.text(640, 232, 410, 22, [{"t": "① Q3 总投入（算力 + 研发 + 质检 + 安全）", "sz": 12.2, "b": True, "c": C_INK}])
s5.text(1040, 224, 158, 30, [{"t": "¥96.4 万", "sz": 21, "b": True, "c": "475569", "f": "DIN Alternate"}], align="r")
s5.rect(640, 264, 558, 32, fill=C_PANEL, radius=True)
s5.rect(640, 264, 126, 32, fill="334155", radius=True)
s5.text(652, 270, 108, 20, [{"t": "投入基线", "sz": 10.8, "b": True, "c": C_WHITE}])
s5.text(640, 304, 558, 20, [{"t": "包含本季度全部系统升级与 540 万次线上调用成本", "sz": 11.2, "c": C_INK2}])

s5.text(640, 354, 436, 22, [{"t": "② 直接省下的人工客服成本（替人工接掉 138 万单）", "sz": 11.6, "b": True, "c": C_INK}])
s5.text(1040, 344, 158, 30, [{"t": "¥427.8 万", "sz": 21, "b": True, "c": C_KLEIN, "f": "DIN Alternate"}], align="r")
s5.rect(640, 384, 558, 32, fill=C_KLEIN, radius=True)
s5.text(654, 390, 320, 20, [{"t": "直接回报 = 投入的 4.44 倍！", "sz": 11.2, "b": True, "c": C_WHITE}])
s5.text(640, 424, 558, 20, [{"t": "按财务核定每单人工综合成本 ¥3.10 计算，不含额外带货收益已大幅回本", "sz": 11.2, "c": C_INK2}])

s5.text(640, 474, 390, 22, [{"t": "③ 额外商业惊喜：售前导购顺手多带的成交额", "sz": 12.2, "b": True, "c": C_INK}])
s5.text(1010, 466, 188, 30, [{"t": "+¥680 万 GMV", "sz": 20, "b": True, "c": C_MINT_D, "f": "DIN Alternate"}], align="r")
s5.text(640, 504, 558, 38, [{"t": "AI 帮顾客对比参数、推荐尺码型号，直接辅助促成 680 万销售额（不计入 ROI 的白赚增量）", "sz": 11.2, "c": C_INK2, "lh": 138}])

s5.halo_card(640, 566, 558, 86, border="2E68FF")
s5.text(660, 582, 360, 18, [{"t": "直接财务回报（不含 680 万带货增量）", "sz": 10.6, "b": True, "c": "67E8F9"}])
s5.text(660, 608, 396, 26, [{"runs": [
    {"t": "每投入 ", "sz": 11.8, "c": "E2E8F0"}, {"t": "1 元", "sz": 11.8, "b": True, "c": C_WHITE},
    {"t": "，当季直接省回 ", "sz": 11.8, "c": "E2E8F0"}, {"t": "4.44 元", "sz": 11.8, "b": True, "c": C_MINT}, {"t": " 客服人力", "sz": 11.8, "c": "E2E8F0"},
]}])
s5.text(1026, 588, 152, 42, [{"t": "1 : 4.44", "sz": 32, "b": True, "c": C_MINT, "f": "DIN Alternate"}], align="r")
slides.append(s5)

# ==================== P06 速度与规模（暗黑 TapNow 网点 + 苹果流光 + 霓虹双仪表盘 + 心跳 GIF） ====================
s6 = SlideBuilder(bg_hex=C_VOID, dark=True, bg_media="bg_mesh_dark.jpg")
s6.header("06 / SPEED & VOLUME", [
    {"t": "速度与规模：", "sz": 21.5, "b": True, "c": C_WHITE},
    {"t": "1.12 秒极速出字", "sz": 21.5, "b": True, "c": C_MINT},
    {"t": "（快了一倍），", "sz": 21.5, "b": True, "c": C_WHITE},
    {"t": "407 万单", "sz": 21.5, "b": True, "c": C_AQUA},
    {"t": " AI 独立搞定", "sz": 21.5, "b": True, "c": C_WHITE},
], "06 / 11")

s6.card(56, 122, 602, 554, top_accent=C_AQUA)
s6.text(78, 142, 430, 24, [{"t": "⚡ 响应速度：用户发完消息，1 秒内看到回复", "sz": 13.8, "b": True, "c": C_WHITE}])
s6.pill(528, 140, 108, 24, "等待时间砍半", bg="0F3336", fg=C_MINT, sz=9.5, rad_val=45000)

s6.rect(78, 186, 272, 336, fill="141825", border="293654", radius=True)
s6.picture(114, 242, 200, 124, "chart_m6_ttft.png")
s6.text(84, 386, 260, 22, [{"t": "首字等待时间", "sz": 13, "b": True, "c": C_WHITE}], align="c")
s6.text(84, 414, 260, 20, [{"t": "旧版 2.40秒 → 1.12秒（快 53%）", "sz": 10.8, "b": True, "c": C_MINT}], align="c")

s6.rect(364, 186, 272, 336, fill="141825", border="293654", radius=True)
s6.picture(400, 242, 200, 124, "chart_m6_p95.png")
s6.text(370, 386, 260, 22, [{"t": "整段说完时间", "sz": 13, "b": True, "c": C_WHITE}], align="c")
s6.text(370, 414, 260, 20, [{"t": "旧版 4.60秒 → 2.85秒（快 38%）", "sz": 10.8, "b": True, "c": C_AQUA}], align="c")

s6.picture(78, 536, 558, 46, "anim_wave_telemetry.gif")

s6.rect(78, 598, 558, 56, fill="0E2930", radius=True)
s6.rect(78, 598, 4, 56, fill=C_MINT, radius=False)
s6.text(94, 608, 532, 38, [{"runs": [
    {"t": "人话解读：", "sz": 11.4, "b": True, "c": C_MINT},
    {"t": "告别「正在输入中…」干等，丝滑度达到真人打字速度，用户满意度从 ", "sz": 11.4, "c": "D8E4F8"},
    {"t": "76.5%", "sz": 11.4, "b": True, "c": C_MINT}, {"t": " 涨到 ", "sz": 11.4, "c": "D8E4F8"}, {"t": "87.6%", "sz": 11.4, "b": True, "c": C_AQUA},
], "lh": 135}])

s6.card(680, 122, 544, 554, top_accent=C_MINT)
s6.text(704, 142, 360, 24, [{"t": "📦 540 万次用户对话去哪了？", "sz": 13.8, "b": True, "c": C_WHITE}])
s6.pill(1088, 140, 112, 24, "日均 5.9 万次", bg="0E304A", fg="67E8F9", sz=9.5, rad_val=45000)

s6.rect(704, 192, 372, 62, fill=C_KLEIN, radius=True)
s6.text(722, 200, 330, 26, [{"t": "75.4% AI 独立搞定", "sz": 16, "b": True, "c": C_WHITE}])
s6.text(722, 228, 330, 18, [{"t": "407.0 万次无需人工", "sz": 10.5, "c": "DBEAFE"}])

s6.rect(1080, 192, 120, 62, fill="2A334B", radius=True)
s6.text(1084, 202, 112, 22, [{"t": "24.6%", "sz": 15, "b": True, "c": C_WHITE}], align="c")
s6.text(1084, 226, 112, 18, [{"t": "转人工兜底", "sz": 9.8, "c": "CBD5E1"}], align="c")

for i, (hd, sub, val, bg, bd, vc) in enumerate([
    ("① 3/4 问题由 AI 一站办结", "查物流、办退换、开发票、问商品，用户无需排队等待", "407万", "11204A", "295AC2", C_AQUA),
    ("② 1/4 拿不准的主动转人工", "一旦把握低于 72% 立刻交给人处理，绝不硬答惹怒顾客", "133万", "141C30", "2A3758", "CBD5E1"),
    ("③ 真正替人工省掉的工单", "帮一线客服减负，释放高强度重复问答工时", "138万单", "0D2B2F", "226D6B", C_MINT),
]):
    yy = 312 + i * 116
    s6.rect(704, yy, 496, 98, fill=bg, border=bd, radius=True)
    s6.text(722, yy + 20, 340, 24, [{"t": hd, "sz": 13.5, "b": True, "c": C_WHITE}])
    s6.text(722, yy + 50, 356, 36, [{"t": sub, "sz": 11.4, "c": "A8BAD8", "lh": 136}])
    s6.text(1078, yy + 32, 108, 34, [{"t": val, "sz": 22, "b": True, "c": vc, "f": "DIN Alternate"}], align="r")
slides.append(s6)

# ==================== P07 场景前后横向对比（Blue Halo 冷雾白 + 蓝晕黑选中卡 + 4个月曲线） ====================
s7 = SlideBuilder(bg_hex=C_MIST, dark=False, bg_media="bg_halo_light.jpg")
s7.header("07 / SCENARIO MONTHLY PROGRESSION", [
    {"t": "场景前后对比：", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "退换货 4 个月暴涨 39%", "sz": 21.5, "b": True, "c": C_KLEIN},
    {"t": "，", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "唯独复杂客诉停滞不前", "sz": 21.5, "b": True, "c": C_ROSE_D},
], "07 / 11")

sc7 = [
    ("售后退换货办理", "核心省人力主力", "44% → 83%", "Q3均值 76.0%", True, False),
    ("订单与物流查询", "最高性价比标杆", "64% → 92%", "Q3均值 88.5%", False, False),
    ("售前导购与对比", "顺手多带 ¥680 万", "45% → 74%", "Q3均值 68.5%", False, False),
    ("复杂客诉与赔付", "△ 唯一短板场景", "36% → 44%", "Q3均值 42.5%", False, True),
    ("账号与发票自助", "稳定极低错答", "59% → 88%", "Q3均值 84.0%", False, False),
]
for i, (nm, tg, jmp, q3, active, warn) in enumerate(sc7):
    yy = 122 + i * 114
    if active:
        s7.halo_card(56, yy, 456, 100, border=C_AQUA)
        s7.text(76, yy + 22, 220, 24, [{"t": nm, "sz": 14, "b": True, "c": C_WHITE}])
        s7.text(76, yy + 52, 220, 20, [{"t": tg, "sz": 11.2, "c": "BDD0EC"}])
        s7.text(320, yy + 20, 174, 28, [{"t": jmp, "sz": 18.5, "b": True, "c": C_MINT, "f": "DIN Alternate"}], align="r")
        s7.text(320, yy + 54, 174, 18, [{"t": q3, "sz": 10.8, "c": "9FB0CC"}], align="r")
    else:
        s7.card(56, yy, 456, 100, fill="FFF8FA" if warn else C_WHITE, border=C_ROSE_D if warn else C_BORDER, border_pt=1.5 if warn else 0.95)
        s7.text(76, yy + 22, 220, 24, [{"t": nm, "sz": 14, "b": True, "c": C_INK}])
        s7.text(76, yy + 52, 220, 20, [{"t": tg, "sz": 11.2, "c": C_ROSE_D if warn else C_INK2}])
        s7.text(320, yy + 20, 174, 28, [{"t": jmp, "sz": 18.5, "b": True, "c": C_ROSE_D if warn else C_KLEIN, "f": "DIN Alternate"}], align="r")
        s7.text(320, yy + 54, 174, 18, [{"t": q3, "sz": 10.8, "c": C_MUTED}], align="r")

s7.card(536, 122, 688, 554)
s7.text(560, 140, 420, 24, [{"t": "售后退换货办理：4 个月横向演变对比", "sz": 15.2, "b": True, "c": C_INK}])
s7.text(560, 168, 456, 18, [{"t": "占总流量 26%（140.4 万次）· 6月旧版 vs 7–9月逐月独立解决率走势", "sz": 9.8, "c": C_MUTED}])
s7.pill(1002, 142, 198, 26, "★ 接入工具后连续 3 个月暴涨", bg="E7EEFF", fg=C_KLEIN, sz=9.4, rad_val=45000)

for i, (k, v, sub, vc, sc) in enumerate([
    ("6月旧版 → 9月全量", "44% → 83%", "累计变化 +39.0pp", C_KLEIN, C_MINT_D),
    ("单次成本变化", "¥0.152 → ¥0.088", "Q3 均摊 ¥0.088/次", C_INK, "0284C7"),
    ("胡说错答率（红线 ≤3%）", "1.5%", "✓ 远优于红线", C_MINT_D, C_MINT_D),
]):
    xx = 560 + i * 218
    s7.rect(xx, 202, 206, 94, fill=C_PANEL, border=C_BORDER, radius=True)
    s7.text(xx + 14, 214, 182, 18, [{"t": k, "sz": 10.4, "c": C_MUTED}])
    s7.text(xx + 14, 236, 182, 28, [{"t": v, "sz": 18.5, "b": True, "c": vc, "f": "DIN Alternate"}])
    s7.text(xx + 14, 268, 182, 18, [{"t": sub, "sz": 10.6, "b": True, "c": sc}])

s7.picture(572, 338, 616, 198, "chart_m7_trend.png")

s7.rect(560, 588, 640, 68, fill="E9EFFF", radius=True)
s7.rect(560, 588, 4, 68, fill=C_KLEIN, radius=False)
s7.text(576, 597, 610, 52, [{"runs": [
    {"t": "为什么退换货效果暴涨？", "sz": 10.6, "b": True, "c": C_INK},
    {"t": "6 月旧版只能干聊让用户找人工；7 月接上自动退换工具后，AI 直接核单办理，解决率一路飙升至 ", "sz": 10.6, "c": C_INK2},
    {"t": "83%", "sz": 10.6, "b": True, "c": C_KLEIN},
    {"t": "（对照下方虚线：唯独复杂客诉卡死在 43.5%）。", "sz": 10.6, "c": C_INK2},
], "lh": 134}])
slides.append(s7)

# ==================== P08 暗黑高潮 · 省钱引擎（TapNow 网点 + 苹果流光 + 路由粒子 GIF） ====================
s8 = SlideBuilder(bg_hex=C_VOID, dark=True, bg_media="bg_mesh_dark.jpg")
s8.header("08 / INTELLIGENT ROUTING ENGINE", [
    {"t": "省钱引擎：", "sz": 21.5, "b": True, "c": C_WHITE},
    {"t": "「看题分班 + 答案缓存」", "sz": 21.5, "b": True, "c": C_MINT},
    {"t": "，单次对话成本暴降 ", "sz": 21.5, "b": True, "c": C_WHITE},
    {"t": "38.4%", "sz": 21.5, "b": True, "c": C_AQUA},
], "08 / 11")

s8.card(56, 122, 718, 554)
s8.text(74, 140, 536, 22, [{"t": "⚡ 实时工作演示：AI 怎么像医院分诊一样，分配最省钱的模型？", "sz": 12.2, "b": True, "c": C_WHITE}])
s8.pill(624, 138, 132, 24, "单季直省 ¥28.8 万", bg="0E3335", fg=C_MINT, sz=9.4, rad_val=45000)
s8.picture(73, 178, 684, 326, "anim_routing_flow.gif")

for i, (k, v, vc) in enumerate([
    ("简单问题 · 轻量小模型", "68% · 3分8/次", C_AQUA),
    ("常见重复 · 缓存直接答", "24% · 0毫秒", C_MINT),
    ("疑难杂症 · 旗舰大模型", "32% · 1毛8/次", "A5B4FC"),
]):
    x = 74 + i * 230
    s8.rect(x, 590, 218, 66, fill="131C33", border="29385A", radius=True)
    s8.text(x + 14, 602, 192, 18, [{"t": k, "sz": 10.0, "c": "9FB0CC"}])
    s8.text(x + 14, 624, 192, 26, [{"t": v, "sz": 15.5, "b": True, "c": vc}])

for i, (tit, bdg, bbg, bfg, oldv, newv, nc, gif_n, sub) in enumerate([
    ("单次对话算力成本", "▼ 省了 38.4%", "0E3335", C_MINT, "¥0.138", "¥0.085", C_AQUA, "anim_arrow_aqua_dark.gif", "不再全量调用最贵的大模型，一季度直接省下 ¥28.8 万算力费"),
    ("线上胡说错答率", "▼ 少错 61%", "0E3335", C_MINT, "4.1%", "1.6%", C_MINT, "anim_arrow_mint_dark.gif", "回答前先核对准确知识条文，拿不准的直接安全转人工"),
    ("独立搞定率 & 出字速度", "▲ 涨 13.6%", "172A63", "93B8FF", "61.8%", "75.4%", "A5B4FC", "anim_arrow_iris_dark.gif", "又快又准：首字等待从 2.15 秒压缩到 1.12 秒"),
]):
    yy = 122 + i * 190
    s8.card(794, yy, 430, 174)
    s8.text(816, yy + 20, 240, 22, [{"t": tit, "sz": 12.6, "b": True, "c": "D8E4F8"}])
    s8.pill(1098, yy + 18, 104, 24, bdg, bg=bbg, fg=bfg, sz=9.5, rad_val=45000)
    s8.text(816, yy + 66, 86, 28, [{"t": oldv, "sz": 17.5, "c": "7485A6", "strike": True, "f": "DIN Alternate"}])
    s8.picture(904, yy + 70, 66, 22, gif_n)
    s8.text(978, yy + 58, 220, 42, [{"t": newv, "sz": 29, "b": True, "c": nc, "f": "DIN Alternate"}])
    s8.text(816, yy + 120, 386, 38, [{"t": sub, "sz": 11.2, "c": "A8BAD8", "lh": 138}])
slides.append(s8)

# ==================== P09 核心洞察（Blue Halo 冷雾白 × 霓虹红/克莱因蓝/极黑面积色块） ====================
s9 = SlideBuilder(bg_hex=C_MIST, dark=False, bg_media="bg_halo_light.jpg")
s9.header("09 / THE REAL BOTTLENECK", [
    {"t": "核心洞察：AI 已经够聪明，", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "65% 的错答其实卡在「两件业务小事」", "sz": 21.5, "b": True, "c": C_ROSE_D},
], "09 / 11")

s9.card(56, 122, 600, 554)
s9.text(80, 142, 540, 24, [{"t": "谜题拆解：剩下的错题，到底都错在哪了？", "sz": 14.5, "b": True, "c": C_INK}])
s9.text(80, 170, 540, 20, [{"t": "色块越大 = 问题越致命：红蓝两块加起来占了整整 65%", "sz": 11.2, "c": C_MUTED}])

s9.rect(80, 208, 294, 444, fill="DF224C", radius=True, rad_val=6000)
s9.pill(98, 226, 198, 24, "第 1 大元凶 · 根本不是 AI 笨", bg="EB5777", fg=C_WHITE, sz=9.4, rad_val=45000)
s9.text(98, 456, 250, 48, [{"t": "38%", "sz": 38, "b": True, "c": C_WHITE, "f": "DIN Alternate"}])
s9.text(98, 514, 258, 26, [{"t": "活动改了，手册没更新", "sz": 15.5, "b": True, "c": C_WHITE}])
s9.text(98, 548, 258, 86, [{"t": "大促满减、运费险规则一变动，知识库还是旧文档，AI 只能照着旧规矩答，白白答错。", "sz": 11.4, "c": "FFE4EA", "lh": 145}])

s9.rect(386, 208, 246, 246, fill=C_KLEIN, radius=True, rad_val=6000)
s9.pill(404, 226, 194, 24, "第 2 大元凶 · 不该让 AI 硬扛", bg="4570FF", fg=C_WHITE, sz=9.4, rad_val=45000)
s9.text(404, 306, 200, 46, [{"t": "27%", "sz": 36, "b": True, "c": C_WHITE, "f": "DIN Alternate"}])
s9.text(404, 360, 212, 24, [{"t": "吵架客诉，安抚难", "sz": 14.8, "b": True, "c": C_WHITE}])
s9.text(404, 390, 212, 50, [{"t": "用户情绪激动反复追问时，AI 越解释越容易激怒顾客。", "sz": 11.2, "c": "DBEAFE", "lh": 140}])

s9.rect(386, 466, 246, 186, fill="090E1E", border="2459A8", radius=True, rad_val=6000)
s9.pill(404, 482, 100, 22, "其余长尾问题", bg="263354", fg=C_WHITE, sz=9.2, rad_val=45000)
s9.text(404, 516, 160, 36, [{"t": "35%", "sz": 27, "b": True, "c": C_MINT, "f": "DIN Alternate"}])
s9.text(404, 558, 212, 38, [{"t": "系统超时 (21%) + 赔付边界 (14%)", "sz": 12.4, "b": True, "c": C_WHITE, "lh": 130}])
s9.text(404, 606, 212, 38, [{"t": "外部物流接口抖动与超额判定，属常规工程加固。", "sz": 10.4, "c": "CBD5E1", "lh": 135}])

for i, (kick, acc, hd, body, act_k, act_v) in enumerate([
    ("TRUTH 01 // 破局关键在「同步」，不在换模型", C_ROSE_D, "不用花大钱换更贵的模型，把「规则更新」接通给 AI 就能消灭近 4 成错答",
     "AI 答错并非理解力不够，而是拿到了过期的参考书。只要把运营后台与 AI 知识库自动连上，规则改动 10 分钟内生效，零算力成本即可砍掉最大错因。",
     "👉 Q4 行动：", "10 月上线规则自动同步，错答率再压到 ≤ 1.2%"),
    ("TRUTH 02 // 复杂客诉放弃「全自动」，改做「人机搭档」", C_KLEIN, "客诉只占 12% 流量却吃掉近 1/4 算力，别逼 AI 去哄生气的用户",
     "复杂赔付本就需要人的同理心。把 AI 从「独自硬扛」改成「人工客服的副驾驶（秒出历史订单摘要 + 赔付建议）」，既省算力，又能把满意度从 74.5% 拉到 85%+。",
     "👉 Q4 行动：", "11 月上线情绪秒转人工 + AI 辅助坐席摘要卡"),
]):
    yy = 122 + i * 288
    s9.card(680, yy, 544, 266, top_accent=acc)
    s9.text(704, yy + 22, 496, 20, [{"t": kick, "sz": 10.8, "b": True, "c": acc}])
    s9.text(704, yy + 48, 496, 58, [{"t": hd, "sz": 16.2, "b": True, "c": C_INK, "lh": 134}])
    s9.text(704, yy + 114, 496, 78, [{"t": body, "sz": 12.0, "c": C_INK2, "lh": 146}])
    s9.rect(704, yy + 206, 496, 40, fill="09122B", radius=True)
    s9.text(718, yy + 217, 474, 22, [{"runs": [{"t": act_k, "sz": 10.8, "b": True, "c": C_MINT}, {"t": act_v, "sz": 10.8, "b": True, "c": C_WHITE}]}])
slides.append(s9)

# ==================== P10 Q4 降本增效规划（Blue Halo × PPTPro 4 栏 + 动态发光彗星曲线 GIF） ====================
s10 = SlideBuilder(bg_hex=C_MIST, dark=False, bg_media="bg_halo_light.jpg")
s10.header("10 / Q4 ROADMAP · COST DOWN & EFFICIENCY UP", [
    {"t": "Q4 核心规划（降本增效）：", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "成本压到 6 分 5", "sz": 21.5, "b": True, "c": C_KLEIN},
    {"t": "，回报冲刺 ", "sz": 21.5, "b": True, "c": C_INK},
    {"t": "1 : 5.5+", "sz": 21.5, "b": True, "c": C_MINT_D},
], "10 / 11")

s10.card(56, 122, 1168, 522)
cols10 = [
    ("STEP 01 · 10月", "止血：规则自动同步", "消灭 38% 过期错答", "运营后台改动大促规则，10 分钟内自动同步给 AI，旧规则自动下架。", "错答率压至", "≤ 1.2%", "ECF1FE", "CCDAFC", C_KLEIN),
    ("STEP 02 · 11月上", "提效：客诉人机搭档", "攻克唯一短板场景", "识别用户生气立刻转人工，AI 在旁边秒出订单摘要与赔付建议卡。", "客诉满意度", "85%+", "E9F6FD", "C3E5F6", "0284C7"),
    ("STEP 03 · 11月下", "降本：缓存扩容翻倍", "常见题 40% 零成本答", "高频答案缓存命中率从 24% 扩至 40%，备战大促算力不暴涨。", "单次成本降至", "≤ 6分5", "EFEFFE", "D1D3FC", "4F46E5"),
    ("STEP 04 · 12月", "放量：全业务复利", "规模化复制回报", "平稳扛住双 11 洪峰，把成熟模式复制到全站售后与导购业务。", "花 1 块赚回", "5.5元+", "E7F9F5", "BAEEE3", C_MINT_D),
]
gap10 = 16.0
cw10 = (1124 - 3 * gap10) / 4.0
for i, (st, hd, pil, desc, kl, kv, bg, bd, acc) in enumerate(cols10):
    x = 78 + i * (cw10 + gap10)
    s10.rect(x, 140, cw10, 486, fill=bg, border=bd, border_pt=1.0, radius=True)
    s10.text(x + 16, 156, 230, 18, [{"t": st, "sz": 10.2, "b": True, "c": acc, "f": "Menlo"}])
    s10.text(x + 16, 178, 240, 26, [{"t": hd, "sz": 15.2, "b": True, "c": C_INK}])
    s10.rect(x + 16, 212, cw10 - 32, 0.9, fill=bd, radius=False, dash=True)
    s10.pill(x + 16, 228, 164, 25, pil, bg=acc, fg=C_WHITE, sz=9.6, rad_val=45000)
    s10.text(x + 16, 264, cw10 - 32, 92, [{"t": desc, "sz": 12.2, "c": C_INK2, "lh": 150}])

s10.picture(78, 392, 1124, 166, "anim_pptpro_curve.gif")

for i, (_, _, _, _, kl, kv, _, bd, acc) in enumerate(cols10):
    x = 78 + i * (cw10 + gap10)
    s10.rect(x + 16, 566, cw10 - 32, 44, fill=C_WHITE, border=bd, radius=True)
    s10.text(x + 28, 577, 110, 22, [{"t": kl, "sz": 11.4, "b": True, "c": C_INK}])
    s10.text(x + 132, 575, 108, 26, [{"t": kv, "sz": 14.5, "b": True, "c": acc}], align="r")

s10.text(60, 654, 780, 20, [{"t": "* 注：双 11 峰值并发算力预算与坐席培训方案待 10 月初压测/排期落定后补齐（不预估编造）", "sz": 10.2, "c": C_MUTED}])
s10.text(920, 654, 300, 20, [{"t": "Q4 TARGET // COST ↓24% · ROI ↑24%", "sz": 10.2, "c": C_MUTED, "f": "Menlo"}], align="r")
slides.append(s10)

# ==================== P11 终章拍板（TapNow 像素精灵天团 × 苹果液态流光 × 蓝光光晕卡） ====================
s11 = SlideBuilder(bg_hex=C_VOID, dark=True, bg_media="bg_mesh_dark.jpg")
s11.rect(56, 58, 14, 2.4, fill=C_MINT, radius=True)
s11.text(78, 50, 520, 18, [{"t": "11 / EXECUTIVE APPROVAL", "sz": 9.8, "b": True, "c": C_MINT, "f": "Menlo"}])
s11.text(56, 80, 620, 108, [
    {"t": "Q3 已验证回本，", "sz": 38, "b": True, "c": C_WHITE, "sp": 4},
    {"runs": [{"t": "提请拍板 ", "sz": 38, "b": True, "c": C_WHITE}, {"t": "Q4 降本增效", "sz": 38, "b": True, "c": C_MINT}]}
])
s11.text(56, 204, 560, 56, [
    {"t": "灵犀 2.0 已跑通「花 1 块省 4.44 块」的商业正循环。提请现场拍板以下 3 项关键资源授权。", "sz": 13.8, "c": "B8C9E4", "lh": 152}
])

s11.halo_card(728, 114, 496, 142, border="3B6BFF")
s11.picture(848, 60, 62, 56, "px_bot_amber.png")
s11.picture(936, 50, 74, 67, "px_bot_mint.png")
s11.picture(1034, 60, 62, 56, "px_bot_cyan.png")
s11.text(748, 130, 456, 18, [{"t": "Q4 FINAL TARGET", "sz": 10, "b": True, "c": C_MINT, "f": "Menlo"}], align="c")
s11.text(748, 152, 456, 56, [{"t": "ROI 1 : 5.5+", "sz": 42, "b": True, "c": C_WHITE, "f": "DIN Alternate"}], align="c")
s11.text(748, 214, 456, 24, [{"runs": [
    {"t": "单次成本 ", "sz": 12.2, "c": "CBD5E1"}, {"t": "≤ 6 分 5", "sz": 12.2, "b": True, "c": C_WHITE},
    {"t": "  ｜  错答率 ", "sz": 12.2, "c": "CBD5E1"}, {"t": "≤ 1.2%", "sz": 12.2, "b": True, "c": C_MINT},
]}], align="c")

for i, (tag, tbg, tfg, hd, body, ok) in enumerate([
    ("拍板 01", "162D66", "93B8FF", "批复规则自动同步联调", "10 月优先打通运营后台与知识库，10 分钟自动更新规则，一举消除近 4 成过期错答。", True),
    ("拍板 02", "0E304A", "67E8F9", "授权客诉切入人机搭档", "停止在复杂客诉硬扛全自动，11 月上线情绪秒转人工 + AI 辅助摘要，把满意度拉回 85%+。", False),
    ("拍板 03", "0E3335", C_MINT, "压测后批复双 11 弹性算力", "10 月 8 日拿到压测峰值报告后同步补报弹性算力预算，确保大促零卡顿、单价再降 24%。", False),
]):
    x = 56 + i * 395
    s11.card(x, 368, 378, 198, border=C_MINT if ok else "2A385C", border_pt=1.3 if ok else 0.95)
    s11.pill(x + 22, 388, 76, 24, tag, bg=tbg, fg=tfg, sz=9.8, rad_val=45000)
    if ok:
        s11.pill(x + 332, 388, 24, 24, "✓", bg=C_MINT, fg="041A18", sz=11, rad_val=18000)
    else:
        s11.rect(x + 332, 388, 24, 24, fill=None, border="5B6E94", border_pt=1.4, radius=True, rad_val=18000)
    s11.text(x + 22, 428, 336, 28, [{"t": hd, "sz": 15.2, "b": True, "c": C_WHITE}])
    s11.text(x + 22, 466, 336, 86, [{"t": body, "sz": 11.8, "c": "B5C6E2", "lh": 150}])

s11.rect(56, 628, 1168, 1.0, fill="2A385C", radius=False)
s11.text(56, 642, 600, 20, [{"t": "NEXUS AI AGENT 2.0 // 灵犀 AI LAB", "sz": 10.5, "c": "9FB0CC", "f": "Menlo"}])
s11.text(900, 642, 324, 20, [{"t": "THANK YOU · Q&A", "sz": 10.5, "c": "9FB0CC", "f": "Menlo"}], align="r")
slides.append(s11)

# ==================== 5. 打包标准 OOXML .pptx ====================
CONTENT_TYPES = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="png" ContentType="image/png"/>
  <Default Extension="jpg" ContentType="image/jpeg"/>
  <Default Extension="gif" ContentType="image/gif"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
  <Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>
  <Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>
  <Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>
  ''' + "".join(
      f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
      for i in range(1, len(slides) + 1)
  ) + '</Types>'

ROOT_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
</Relationships>'''

PRES_XML = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" saveSubsetFonts="1">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst>''' + "".join(
      f'<p:sldId id="{255 + i}" r:id="rId{i + 4}"/>' for i in range(1, len(slides) + 1)
  ) + f'''</p:sldIdLst>
  <p:sldSz cx="{SLIDE_W}" cy="{SLIDE_H}" type="screen16x9"/>
  <p:notesSz cx="{SLIDE_H}" cy="{SLIDE_W}"/>
</p:presentation>'''

PRES_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/presProps" Target="presProps.xml"/>
  <Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/viewProps" Target="viewProps.xml"/>
  <Relationship Id="rId4" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/tableStyles" Target="tableStyles.xml"/>
  ''' + "".join(
      f'<Relationship Id="rId{i + 4}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slide" Target="slides/slide{i}.xml"/>'
      for i in range(1, len(slides) + 1)
  ) + '</Relationships>'

SLIDE_MASTER = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>
    <p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/></p:spTree>
  </p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
</p:sldMaster>'''

SLIDE_MASTER_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>'''

SLIDE_LAYOUT = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" type="blank" preserve="1">
  <p:cSld name="Blank"><p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr/></p:spTree></p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>'''

SLIDE_LAYOUT_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>'''

THEME_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="BlueHaloTapNow">
  <a:themeElements>
    <a:clrScheme name="BlueHaloTapNow">
      <a:dk1><a:srgbClr val="090D1A"/></a:dk1><a:lt1><a:srgbClr val="EEF2F8"/></a:lt1>
      <a:dk2><a:srgbClr val="0A1024"/></a:dk2><a:lt2><a:srgbClr val="E9EFF9"/></a:lt2>
      <a:accent1><a:srgbClr val="1146FF"/></a:accent1><a:accent2><a:srgbClr val="00D4FF"/></a:accent2>
      <a:accent3><a:srgbClr val="4BF2DF"/></a:accent3><a:accent4><a:srgbClr val="8E97FF"/></a:accent4>
      <a:accent5><a:srgbClr val="FF3B6B"/></a:accent5><a:accent6><a:srgbClr val="FFD15C"/></a:accent6>
      <a:hlink><a:srgbClr val="1146FF"/></a:hlink><a:folHlink><a:srgbClr val="6E7C99"/></a:folHlink>
    </a:clrScheme>
    <a:fontScheme name="HiraginoSans">
      <a:majorFont><a:latin typeface="Hiragino Sans GB"/><a:ea typeface="Hiragino Sans GB"/><a:cs typeface="Hiragino Sans GB"/></a:majorFont>
      <a:minorFont><a:latin typeface="Hiragino Sans GB"/><a:ea typeface="Hiragino Sans GB"/><a:cs typeface="Hiragino Sans GB"/></a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="BlueHaloTapNow">
      <a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
      <a:lnStyleLst><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="9525"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
      <a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
      <a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>'''

PRES_PROPS = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:presentationPr xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"/>'
VIEW_PROPS = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><p:viewPr xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"><p:normalViewPr/><p:slideViewPr/></p:viewPr>'
TABLE_STYLES = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>'

MEDIA_FILES = [
    "bg_mesh_dark.jpg", "bg_halo_light.jpg",
    "px_bot_amber.png", "px_bot_mint.png", "px_bot_cyan.png", "px_mega.png",
    "chart_m4_leap.png", "chart_m5_donut.png", "chart_m6_ttft.png", "chart_m6_p95.png", "chart_m7_trend.png",
    "anim_v1v2_sim.gif",
    "anim_arrow_aqua_dark.gif", "anim_arrow_mint_dark.gif", "anim_arrow_iris_dark.gif",
    "anim_arrow_aqua_halo.gif", "anim_arrow_mint_halo.gif", "anim_arrow_iris_halo.gif",
    "anim_wave_telemetry.gif", "anim_routing_flow.gif", "anim_pptpro_curve.gif",
]

with zipfile.ZipFile(OUT_PPTX, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("[Content_Types].xml", CONTENT_TYPES)
    zf.writestr("_rels/.rels", ROOT_RELS)
    zf.writestr("ppt/presentation.xml", PRES_XML)
    zf.writestr("ppt/_rels/presentation.xml.rels", PRES_RELS)
    zf.writestr("ppt/slideMasters/slideMaster1.xml", SLIDE_MASTER)
    zf.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", SLIDE_MASTER_RELS)
    zf.writestr("ppt/slideLayouts/slideLayout1.xml", SLIDE_LAYOUT)
    zf.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", SLIDE_LAYOUT_RELS)
    zf.writestr("ppt/theme/theme1.xml", THEME_XML)
    zf.writestr("ppt/presProps.xml", PRES_PROPS)
    zf.writestr("ppt/viewProps.xml", VIEW_PROPS)
    zf.writestr("ppt/tableStyles.xml", TABLE_STYLES)
    for mname in MEDIA_FILES:
        zf.write(MEDIA_DIR / mname, f"ppt/media/{mname}")
    for i, sl in enumerate(slides, 1):
        zf.writestr(f"ppt/slides/slide{i}.xml", sl.to_xml())
        zf.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", sl.rels_xml())

with zipfile.ZipFile(OUT_PPTX, "r") as zf:
    for nm in zf.namelist():
        if nm.endswith((".xml", ".rels")):
            ET.fromstring(zf.read(nm))
print(f"Built & verified V3 Blue-Halo × Mesh × TapNow PPTX: {OUT_PPTX} ({OUT_PPTX.stat().st_size:,} bytes)")
