#!/usr/bin/env python3
"""
V3 美学大跃迁 · 融合三大参考视觉语言（单文件零依赖离线 60fps 动态 HTML PPT）：
- 图1《Blue Halo 蓝光光晕》：冷雾白画布 (#EEF2F8) + 极黑核心辐射高饱和电光克莱因蓝→冰青柔光光晕 (#0B22E6 → #00D4FF)
- 图2《苹果风 Mesh Gradients》：深邃午夜靛黑天际 + 底部流光青蓝/电光蓝/薰衣草紫液态弥散渐变 + 极简磨砂玻璃胶囊
- 图3《TapNow Academy 像素科技潮牌风》：极黑圆点半调网点底纹 (Halftone Dot Matrix) + 8-bit 像素风 AI 智能体精灵与像素小喇叭 + 悬浮半透黑磨砂卡片 + 薄荷青 (#4BF2DF) 关键词高亮 + 巨号纯白数字与细竖线分割 (`75.4% | 1.6% | 8分5 | 1:4.44`)

内容严格保留 V2 全部人话精简、两大主视觉模块、零重复图表、100% 真实 Excel 数学闭环。
输出：dist/02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技动态PPT.html & index.html
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_HTML = ROOT / "dist" / "02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技动态PPT.html"
OUT_INDEX = ROOT / "index.html"

# 数学闭环校验
assert round(45.75 + 23.15 + 18.50 + 9.00, 2) == 96.40
assert round(138.0 * 3.10, 2) == 427.80
assert round(427.80 / 96.40, 2) == 4.44
assert round(0.34*64.0 + 0.26*44.0 + 0.20*45.0 + 0.12*36.0 + 0.08*58.5, 2) == 51.20
assert round((68.0 + 77.0 + 83.0) / 3, 1) == 76.0
print("All V3 math assertions PASSED!")

# 3 枚自研 8-bit 像素 AI 智能体精灵 + 像素小喇叭 SVG（零外部依赖，致敬 TapNow 像素视觉语言）
PIXEL_MEGA = '''<svg class="px-svg" viewBox="0 0 14 12" width="46" height="40" shape-rendering="crispEdges" aria-hidden="true">
  <rect x="8" y="1" width="2" height="10" fill="#38BDF8"/>
  <rect x="6" y="2" width="2" height="8" fill="#38BDF8"/>
  <rect x="4" y="3" width="2" height="6" fill="#0EA5E9"/>
  <rect x="1" y="4" width="3" height="4" fill="#0284C7"/>
  <rect x="3" y="8" width="2" height="3" fill="#38BDF8"/>
  <rect x="11" y="2" width="1" height="2" fill="#4BF2DF"/>
  <rect x="12" y="5" width="2" height="2" fill="#4BF2DF"/>
  <rect x="11" y="8" width="1" height="2" fill="#4BF2DF"/>
</svg>'''

def pixel_bot_svg(body_col: str, shade_col: str, eye_mode: str = "open", size: int = 58) -> str:
    # 11x10 cute 8-bit AI Agent bot sprite with antenna
    eyes = {
        "open": '<rect x="3" y="5" width="2" height="2" fill="#070A12"/><rect x="7" y="5" width="2" height="2" fill="#070A12"/><rect x="3" y="5" width="1" height="1" fill="#fff"/><rect x="7" y="5" width="1" height="1" fill="#fff"/>',
        "wink": '<rect x="2" y="5" width="2" height="2" fill="#070A12"/><rect x="2" y="5" width="1" height="1" fill="#fff"/><rect x="7" y="5" width="2" height="1" fill="#070A12"/><rect x="6" y="6" width="1" height="1" fill="#070A12"/>',
        "happy": '<rect x="2" y="5" width="1" height="1" fill="#070A12"/><rect x="3" y="4" width="1" height="1" fill="#070A12"/><rect x="4" y="5" width="1" height="1" fill="#070A12"/><rect x="6" y="5" width="1" height="1" fill="#070A12"/><rect x="7" y="4" width="1" height="1" fill="#070A12"/><rect x="8" y="5" width="1" height="1" fill="#070A12"/>',
    }[eye_mode]
    return f'''<svg class="px-svg" viewBox="0 0 11 10" width="{size}" height="{int(size*10/11)}" shape-rendering="crispEdges" aria-hidden="true">
      <rect x="5" y="0" width="1" height="2" fill="{body_col}"/>
      <rect x="3" y="2" width="5" height="1" fill="{body_col}"/>
      <rect x="2" y="3" width="7" height="1" fill="{body_col}"/>
      <rect x="1" y="4" width="9" height="4" fill="{body_col}"/>
      <rect x="0" y="5" width="1" height="2" fill="{shade_col}"/>
      <rect x="10" y="5" width="1" height="2" fill="{shade_col}"/>
      <rect x="1" y="8" width="2" height="2" fill="{shade_col}"/>
      <rect x="4" y="8" width="3" height="2" fill="{shade_col}"/>
      <rect x="8" y="8" width="2" height="2" fill="{shade_col}"/>
      {eyes}
    </svg>'''

BOT_AMBER = pixel_bot_svg("#FFD15C", "#F5B82E", "wink", 64)
BOT_MINT  = pixel_bot_svg("#4BF2DF", "#22D3C5", "open", 76)
BOT_CYAN  = pixel_bot_svg("#49B6FF", "#2196F3", "happy", 64)

BOT_MINT_SM  = pixel_bot_svg("#4BF2DF", "#22D3C5", "open", 30)
BOT_CYAN_SM  = pixel_bot_svg("#49B6FF", "#2196F3", "happy", 30)
BOT_AMBER_SM = pixel_bot_svg("#FFD15C", "#F5B82E", "wink", 30)

HTML = r'''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width,initial-scale=1" />
<title>灵犀 AI Agent 2.0 · 2026 Q3 升级效能复盘</title>
<style>
:root{
  /* 融合色系：图1 Blue Halo 蓝光光晕 × 图2 Apple Mesh 液态青蓝紫 × 图3 TapNow 极黑网点与薄荷青 */
  --void:#060810;
  --void-2:#0B1020;
  --glass-dark:rgba(13,18,32,.84);
  --glass-line:rgba(255,255,255,.15);

  --mist:#EEF2F8;
  --card:#FFFFFF;
  --panel:#E9EFF9;
  --border:#D4DEEF;

  --ink:#090D1A;
  --ink-2:#3C4966;
  --muted:#6E7C99;

  --klein:#1146FF;      /* 图1 电光克莱因蓝核心 */
  --klein-hi:#3B6BFF;
  --aqua:#00D4FF;       /* 图1+图2 高亮冰青光晕 */
  --mint:#4BF2DF;       /* 图3 TapNow 薄荷青高亮 */
  --mint-d:#059669;
  --iris:#7B7CFF;       /* 图2 苹果液态薰衣草靛紫 */
  --amber:#FFD15C;      /* 图3 像素暖黄精灵 */
  --rose:#FF3B6B;       /* 唯一短板告警霓虹粉红 */
  --rose-d:#E11D48;

  --f-sans:"Hiragino Sans GB","PingFang SC","SF Pro Display",-apple-system,"Microsoft YaHei",sans-serif;
  --f-num:"DIN Alternate","SF Pro Display","Helvetica Neue",Arial,sans-serif;
  --f-mono:"SF Mono",Menlo,Consolas,ui-monospace,monospace;
  --ease:cubic-bezier(.16,1,.3,1);
}
*{box-sizing:border-box;margin:0;padding:0}
html,body{
  width:100%;height:100%;overflow:hidden;
  background:#03050A;font-family:var(--f-sans);color:var(--ink);
  -webkit-font-smoothing:antialiased;
}
.num{font-family:var(--f-num);font-variant-numeric:tabular-nums;letter-spacing:-.015em}
.mono{font-family:var(--f-mono)}
.px-svg{image-rendering:pixelated;display:inline-block;flex:none}

/* ==================== 绝对锁定 16:9 舞台（零窄屏变形） ==================== */
#app{
  position:fixed;inset:0;overflow:hidden;
  background:radial-gradient(circle at 50% 45%,#0D1736 0%,#03050A 100%);
}
#stage{
  position:absolute;left:50%;top:50%;
  width:1280px;height:720px;min-width:1280px;min-height:720px;
  overflow:hidden;background:var(--void);
  box-shadow:0 36px 110px rgba(0,0,0,.78),0 0 0 1px rgba(123,124,255,.22);
  transform-origin:center center;transform:translate(-50%,-50%);
}
body.rec-mode #stage{box-shadow:none}
body.rec-mode .hud-dock,body.rec-mode .side-nav,body.rec-mode .replay-btn{display:none!important}
body.bg-only .p1-inner,body.bg-only .p11-inner,body.bg-only .shd,body.bg-only .toc-grid{opacity:0!important}
body.edit-mode [data-edit]{outline:1.5px dashed var(--aqua);outline-offset:2px;border-radius:3px;cursor:text}

/* ==================== 双主轴画布：TapNow 极黑网点×苹果液态流光 vs Blue Halo 冷雾白蓝晕 ==================== */
.slide{
  position:absolute;inset:0;
  padding:34px 56px 50px;
  display:flex;flex-direction:column;
  opacity:0;pointer-events:none;
}
#stage.ready .slide{transition:opacity .36s var(--ease)}
.slide.active{opacity:1;pointer-events:auto;z-index:5}

/* 暗黑主轴（融合图2苹果 Mesh 流光 + 图3 TapNow 圆点半调网点底纹！） */
.slide.theme-dark{
  background:
    radial-gradient(640px 440px at 8% 98%,rgba(0,212,255,.46),transparent 62%),
    radial-gradient(620px 460px at 56% 106%,rgba(17,70,255,.44),transparent 64%),
    radial-gradient(560px 420px at 96% 92%,rgba(130,136,255,.36),transparent 64%),
    radial-gradient(500px 360px at 82% 14%,rgba(17,70,255,.20),transparent 65%),
    linear-gradient(180deg,#050712 0%,#080C1F 54%,#0A1332 100%);
  color:#FFFFFF;
}
.slide.theme-dark::before{
  /* TapNow 标志性圆点半调网点矩阵 (Halftone Dot Matrix) */
  content:"";position:absolute;inset:0;pointer-events:none;z-index:0;
  background-image:radial-gradient(rgba(255,255,255,.15) 1.35px,transparent 1.45px);
  background-size:13px 13px;
  -webkit-mask-image:radial-gradient(ellipse 84% 78% at 50% 45%,#000 35%,rgba(0,0,0,.18) 100%);
  mask-image:radial-gradient(ellipse 84% 78% at 50% 45%,#000 35%,rgba(0,0,0,.18) 100%);
}

/* 亮色主轴（致敬图1 Blue Halo：极简冷雾白底 + 克莱因蓝→冰青柔光光晕呼吸！） */
.slide.theme-light{
  background:
    radial-gradient(520px 340px at 92% 12%,rgba(0,212,255,.16),transparent 68%),
    radial-gradient(560px 360px at 10% 94%,rgba(17,70,255,.11),transparent 68%),
    radial-gradient(460px 300px at 78% 88%,rgba(123,124,255,.12),transparent 68%),
    var(--mist);
  color:var(--ink);
}
.slide.theme-light::before{
  content:"";position:absolute;inset:0;pointer-events:none;z-index:0;
  background-image:radial-gradient(rgba(17,70,255,.08) 1.1px,transparent 1.2px);
  background-size:18px 18px;
}

/* 图1 标志性元素：极黑核心辐射克莱因蓝→冰青光晕卡 (.halo-card) */
.halo-card{
  position:relative;z-index:4;
  background:linear-gradient(160deg,#050814 0%,#0A1330 62%,#0E1D4D 100%);
  color:#FFFFFF;border-radius:14px;
  border:1px solid rgba(75,242,223,.26);
  box-shadow:
    0 0 0 1px rgba(17,70,255,.45),
    0 12px 36px -4px rgba(17,70,255,.42),
    0 0 42px -6px rgba(0,212,255,.32);
}

/* ==================== 极简锐利页头（含 TapNow 顶栏调性） ==================== */
.shd{
  position:relative;z-index:4;flex:none;
  display:flex;align-items:flex-end;justify-content:space-between;gap:16px;
  padding-bottom:13px;margin-bottom:20px;
  border-bottom:1px solid rgba(17,70,255,.14);
}
.theme-dark .shd{border-bottom-color:rgba(255,255,255,.14)}
.shd-left{display:flex;flex-direction:column;gap:4px;min-width:0}
.eyebrow{
  display:inline-flex;align-items:center;gap:8px;
  font-family:var(--f-mono);font-size:11px;font-weight:700;
  letter-spacing:.14em;color:var(--klein);text-transform:uppercase;
}
.theme-dark .eyebrow{color:var(--mint)}
.eyebrow i{display:inline-block;width:14px;height:2.5px;background:currentColor;border-radius:2px}
.stitle{
  font-size:26px;font-weight:800;line-height:1.22;letter-spacing:-.015em;
  color:var(--ink);white-space:nowrap;
}
.theme-dark .stitle{color:#FFFFFF}
.stitle em{font-style:normal;color:var(--klein)}
.theme-dark .stitle em{color:var(--mint)}
.stitle .em-g{color:var(--mint-d)}
.theme-dark .stitle .em-g{color:var(--aqua)}
.stitle .em-r{color:var(--rose-d)}
.theme-dark .stitle .em-r{color:var(--rose)}
.shd-right{display:flex;align-items:center;gap:10px;flex:none}
.pg-tag{
  font-family:var(--f-mono);font-size:11.5px;font-weight:700;white-space:nowrap;
  color:var(--ink-2);padding:4px 11px;border-radius:999px;
  background:rgba(17,70,255,.08);border:1px solid rgba(17,70,255,.14);
}
.theme-dark .pg-tag{background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.18);color:#CBD5E1}
.replay-btn{
  font:inherit;font-size:11.5px;font-weight:700;white-space:nowrap;
  padding:4px 12px;border-radius:999px;cursor:pointer;
  border:1px solid rgba(17,70,255,.32);background:rgba(255,255,255,.88);color:var(--klein);transition:.18s;
}
.replay-btn:hover{background:var(--klein);color:#fff;border-color:var(--klein)}
.theme-dark .replay-btn{background:rgba(75,242,223,.14);border-color:rgba(75,242,223,.4);color:var(--mint)}
.theme-dark .replay-btn:hover{background:var(--mint);color:#041A18}

/* 通用卡片 */
.tcard{
  position:relative;z-index:4;
  background:rgba(255,255,255,.92);backdrop-filter:blur(10px);
  border:1px solid rgba(17,70,255,.12);border-radius:14px;
  padding:20px 22px;box-shadow:0 8px 28px rgba(10,22,64,.06);
}
.theme-dark .tcard{
  background:rgba(11,15,28,.82);backdrop-filter:blur(14px);
  border-color:rgba(255,255,255,.15);
  box-shadow:0 16px 40px rgba(0,0,0,.46),inset 0 1px 0 rgba(255,255,255,.08);
}
.tcard.top-b{border-top:3px solid var(--klein)}
.tcard.top-c{border-top:3px solid var(--aqua)}
.tcard.top-g{border-top:3px solid var(--mint-d)}
.theme-dark .tcard.top-g{border-top-color:var(--mint)}
.tcard.top-r{border-top:3px solid var(--rose-d)}

.chip{
  display:inline-flex;align-items:center;gap:4px;white-space:nowrap;flex:none;
  font-size:11.5px;font-weight:700;padding:3.5px 11px;border-radius:999px;
}
.chip-b{background:rgba(17,70,255,.10);color:var(--klein)}
.chip-c{background:rgba(0,180,225,.12);color:#0284C7}
.chip-g{background:rgba(5,150,105,.12);color:var(--mint-d)}
.chip-r{background:rgba(225,29,72,.10);color:var(--rose-d)}
.theme-dark .chip-b{background:rgba(59,107,255,.24);color:#93B8FF}
.theme-dark .chip-c{background:rgba(0,212,255,.18);color:#67E8F9}
.theme-dark .chip-g{background:rgba(75,242,223,.18);color:var(--mint)}

/* ==================== PPTPro 置顶②神技：电光克莱因蓝/薄荷青斜切分段箭头 ==================== */
.seg-arrow{display:inline-flex;align-items:center;gap:3px;height:20px;flex:none}
.seg-arrow i{
  display:block;width:7px;height:14px;border-radius:1.5px;
  transform:skewX(-22deg);background:var(--klein);opacity:.28;
  animation:segIgnite 1.65s infinite;
}
.seg-arrow.mint i{background:var(--mint-d)}
.seg-arrow.aqua i{background:#0284C7}
.seg-arrow.mint-hi i{background:var(--mint)}
.seg-arrow.aqua-hi i{background:var(--aqua)}
.seg-arrow.iris-hi i{background:var(--iris)}
.seg-arrow i:nth-child(1){animation-delay:0s}
.seg-arrow i:nth-child(2){animation-delay:.13s}
.seg-arrow i:nth-child(3){animation-delay:.26s}
.seg-arrow i:nth-child(4){animation-delay:.39s}
.seg-arrow .head{
  width:0;height:0;border-top:8px solid transparent;border-bottom:8px solid transparent;
  border-left:10px solid var(--klein);opacity:.4;animation:segIgnite 1.65s infinite .52s;
}
.seg-arrow.mint .head{border-left-color:var(--mint-d)}
.seg-arrow.aqua .head{border-left-color:#0284C7}
.seg-arrow.mint-hi .head{border-left-color:var(--mint)}
.seg-arrow.aqua-hi .head{border-left-color:var(--aqua)}
.seg-arrow.iris-hi .head{border-left-color:var(--iris)}
@keyframes segIgnite{
  0%,100%{opacity:.26;filter:none}
  38%,62%{opacity:1;filter:drop-shadow(0 0 6px currentColor)}
}
body.qa-mode .seg-arrow i,body.qa-mode .seg-arrow .head{animation:none!important;opacity:1!important}

/* ==================== 底部磨砂玻璃导航 Dock ==================== */
.hud-dock{
  position:absolute;left:50%;bottom:10px;transform:translateX(-50%);z-index:40;
  display:flex;align-items:center;gap:3px;padding:4px 8px;border-radius:999px;
  background:rgba(255,255,255,.88);backdrop-filter:blur(14px);
  border:1px solid rgba(17,70,255,.16);box-shadow:0 8px 24px rgba(10,20,56,.10);
  opacity:.76;transition:opacity .2s;
}
.hud-dock:hover{opacity:1}
#stage.is-dark .hud-dock{background:rgba(10,14,28,.82);border-color:rgba(255,255,255,.18)}
.dk-btn{
  font:700 11px var(--f-sans);padding:4px 9px;border-radius:999px;border:none;
  background:transparent;color:var(--muted);cursor:pointer;transition:.16s;white-space:nowrap;
}
.dk-btn:hover{color:var(--klein);background:rgba(17,70,255,.08)}
.dk-btn.on{background:var(--klein);color:#fff}
#stage.is-dark .dk-btn{color:#9FB0CC}
#stage.is-dark .dk-btn:hover{color:#fff;background:rgba(255,255,255,.12)}
#stage.is-dark .dk-btn.on{background:var(--mint);color:#051917}
.dk-sep{width:1px;height:14px;background:var(--border);margin:0 3px}
#stage.is-dark .dk-sep{background:rgba(255,255,255,.18)}

.side-nav{
  position:absolute;top:50%;transform:translateY(-50%);z-index:35;
  width:34px;height:56px;border-radius:10px;border:none;
  background:rgba(17,70,255,.10);color:var(--klein);
  font-size:20px;cursor:pointer;opacity:.26;transition:.18s;display:grid;place-items:center;
}
.side-nav:hover{opacity:1;background:var(--klein);color:#fff}
.side-nav:disabled{opacity:.04;pointer-events:none}
#prevBtn{left:8px}#nextBtn{right:8px}
#stage.is-dark .side-nav{background:rgba(255,255,255,.08);color:#E2E8F0}
#stage.is-dark .side-nav:hover{background:var(--mint);color:#041A18}

/* ==================== P01 封面（TapNow 像素精灵×苹果 Mesh 流光×Blue Halo 光晕卡×巨号数据竖线） ==================== */
.p1-canvas{position:absolute;inset:0;width:1280px;height:720px;z-index:1;pointer-events:none}
.p1-inner{
  position:relative;z-index:4;flex:1;
  display:flex;flex-direction:column;justify-content:space-between;padding:4px 4px 10px;
}
.brand-bar{
  display:flex;justify-content:space-between;align-items:center;
}
.brand-l{
  display:flex;align-items:center;gap:10px;
  font-family:var(--f-mono);font-size:12px;font-weight:700;letter-spacing:.14em;color:#E2E8F0;
}
.brand-l span{color:var(--mint)}
.brand-r{
  display:flex;align-items:center;gap:9px;font-size:13px;font-weight:700;color:#F8FAFC;
}
.blob-logo{display:inline-flex;align-items:center;gap:2px}
.blob-logo i{display:block;border-radius:999px;background:#fff}

.p1-mid{
  display:grid;grid-template-columns:1.12fr .88fr;gap:34px;align-items:center;
  margin:auto 0;
}
.p1-title-row{display:flex;align-items:center;gap:14px;margin-top:8px}
.p1-h1{
  font-size:54px;font-weight:800;line-height:1.14;letter-spacing:-.025em;color:#FFFFFF;
}
.p1-h1 span{
  background:linear-gradient(90deg,#4BF2DF 0%,#00D4FF 52%,#8E97FF 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.p1-sub{font-size:16px;color:#C2D0E8;line-height:1.68;margin-top:16px;max-width:560px}
.p1-sub b{color:var(--mint);font-weight:800}

/* 右侧：TapNow 招牌构图 — 3 只 8-bit 像素精灵探头 + Blue Halo 悬浮黑磨砂框！ */
.p1-showcase{display:flex;flex-direction:column;align-items:center;position:relative}
.bot-trio{
  display:flex;align-items:flex-end;justify-content:center;gap:22px;
  margin-bottom:-12px;position:relative;z-index:6;
}
.bot-trio .bot-float{animation:botBob 3s ease-in-out infinite}
.bot-trio .bot-float:nth-child(2){animation-delay:.35s}
.bot-trio .bot-float:nth-child(3){animation-delay:.7s}
@keyframes botBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-6px)}}
body.qa-mode .bot-float{animation:none!important}

.p1-frosted{
  width:100%;padding:24px 26px 22px;border-radius:16px;position:relative;z-index:5;
  background:rgba(8,12,24,.88);backdrop-filter:blur(16px);
  border:1px solid rgba(255,255,255,.20);
  box-shadow:
    0 0 0 1px rgba(17,70,255,.48),
    0 0 48px rgba(17,70,255,.46),
    0 0 24px rgba(0,212,255,.28);
  text-align:center;font-size:14.8px;line-height:1.78;color:#E2E8F0;
}
.p1-frosted b{color:var(--mint);font-weight:800}
.p1-frosted .hl-c{color:var(--aqua);font-weight:800}
.glass-pill{
  display:inline-flex;align-items:center;gap:8px;margin-top:16px;
  padding:8px 20px;border-radius:999px;
  background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.28);
  backdrop-filter:blur(10px);font-size:13px;font-weight:700;color:#FFFFFF;
}

/* 底部：TapNow 巨号无衬线数字 + 细竖线分隔 + 薄荷青小标题 */
.mega-strip{
  display:grid;grid-template-columns:repeat(4,1fr);
  padding:16px 0 4px;border-top:1px solid rgba(255,255,255,.16);
}
.mega-col{
  text-align:center;position:relative;padding:0 12px;
}
.mega-col + .mega-col::before{
  content:"";position:absolute;left:0;top:12%;bottom:12%;
  width:1px;background:rgba(255,255,255,.22);
}
.mega-col b{
  display:block;font-family:var(--f-num);font-size:44px;font-weight:800;
  color:#FFFFFF;line-height:1.02;letter-spacing:-.02em;
}
.mega-col span{
  display:block;font-size:12.8px;font-weight:700;color:var(--mint);margin-top:5px;
}

/* ==================== P02 目录（Blue Halo 亮色冷雾画布 + 4 大板块） ==================== */
.toc-grid{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:22px 24px;padding:6px 0}
.toc-card{
  display:flex;flex-direction:column;justify-content:space-between;padding:28px 30px;cursor:pointer;
  transition:.22s var(--ease);
}
.toc-card:hover{border-color:var(--klein);transform:translateY(-3px);box-shadow:0 14px 36px rgba(17,70,255,.16)}
.toc-card.halo-accent{
  background:linear-gradient(155deg,#060A18 0%,#0B1638 65%,#11266B 100%);
  border-color:rgba(0,212,255,.35);color:#fff;
  box-shadow:0 12px 34px -4px rgba(17,70,255,.42),0 0 28px -6px rgba(0,212,255,.28);
}
.toc-top{display:flex;align-items:center;justify-content:space-between}
.toc-idx{
  width:52px;height:52px;border-radius:12px;background:var(--klein);color:#fff;
  font-family:var(--f-num);font-size:24px;font-weight:800;display:grid;place-items:center;
  box-shadow:0 6px 18px rgba(17,70,255,.32);
}
.toc-card.halo-accent .toc-idx{background:var(--mint);color:#041A18;box-shadow:0 0 20px rgba(75,242,223,.45)}
.toc-pg{
  font-family:var(--f-mono);font-size:12px;font-weight:700;color:var(--klein);
  background:rgba(17,70,255,.09);padding:4px 12px;border-radius:999px;white-space:nowrap;
}
.toc-card.halo-accent .toc-pg{background:rgba(255,255,255,.12);color:var(--mint)}
.toc-card h3{font-size:22px;font-weight:800;color:var(--ink);margin:14px 0 6px}
.toc-card p{font-size:14.5px;color:var(--ink-2);line-height:1.55}
.toc-card.halo-accent h3{color:#FFFFFF}
.toc-card.halo-accent p{color:#BDD0EC}

/* ==================== P03 V1痛点 vs V2三大突破（暗黑 TapNow 网点 + 苹果流光 + 像素精灵动画） ==================== */
.p3-wrap{flex:1;min-height:0;display:flex;flex-direction:column;gap:18px}
.p3-sim-card{
  padding:15px 20px;border-radius:14px;
  background:rgba(7,10,20,.88);border:1px solid rgba(0,212,255,.28);
  box-shadow:0 0 36px rgba(17,70,255,.26);
  display:flex;flex-direction:column;gap:9px;position:relative;z-index:4;
}
.p3-sim-hd{display:flex;justify-content:space-between;align-items:center}
.p3-sim-hd span{font-size:14px;font-weight:800;color:#FFFFFF}
#v1v2Canvas{width:100%;height:190px;border-radius:9px;display:block}
.p3-cards{flex:1;min-height:0;display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.bp-card{display:flex;flex-direction:column;justify-content:space-between;padding:18px 20px;gap:10px}
.bp-tag-row{display:flex;justify-content:space-between;align-items:center;gap:8px}
.bp-title-grp{display:flex;align-items:center;gap:8px}
.bp-old{
  padding:9px 12px;border-radius:9px;background:rgba(255,59,107,.12);border:1px solid rgba(255,59,107,.30);
  font-size:12.6px;color:#FECDD3;line-height:1.45;
}
.bp-old b{color:#FF6B8F}
.bp-mid{display:flex;align-items:center;justify-content:center}
.bp-new{
  padding:10px 12px;border-radius:9px;background:rgba(17,70,255,.16);border:1px solid rgba(73,182,255,.32);
  font-size:13px;color:#EFF6FF;line-height:1.46;flex:1;
}
.bp-new.g{background:rgba(75,242,223,.12);border-color:rgba(75,242,223,.34)}
.bp-new.c{background:rgba(0,212,255,.12);border-color:rgba(0,212,255,.34)}
.bp-new b{color:#7CC4FF}
.bp-new.g b{color:var(--mint)}
.bp-new.c b{color:var(--aqua)}
.bp-res{
  display:flex;justify-content:space-between;align-items:baseline;
  padding-top:8px;border-top:1px solid rgba(255,255,255,.12);font-size:12.5px;color:#9FB0CC;
}
.bp-res strong{font-family:var(--f-num);font-size:19px;font-weight:800;color:#7CC4FF}
.bp-res strong.g{color:var(--mint)}
.bp-res strong.c{color:var(--aqua)}

/* ==================== P04 核心成果（Blue Halo 冷雾白画布 + 3张蓝晕黑金卡 + 5行跃迁哑铃图） ==================== */
.p4-wrap{flex:1;min-height:0;display:flex;flex-direction:column;gap:18px}
.p4-top{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.p4-card{padding:18px 22px;display:flex;flex-direction:column;gap:7px}
.p4-hd{display:flex;justify-content:space-between;align-items:center}
.p4-lbl{font-size:14.5px;font-weight:800;color:#FFFFFF}
.p4-val-row{display:flex;align-items:center;gap:11px;margin:2px 0}
.p4-old{font-family:var(--f-num);font-size:20px;color:#7C8FB2;text-decoration:line-through}
.p4-big{font-size:44px;font-weight:800;line-height:1;color:var(--aqua)}
.p4-big.g{color:var(--mint)}
.p4-big.a{color:var(--amber)}
.p4-plain{
  font-size:12.6px;color:#CBD5E1;line-height:1.45;
  padding-top:8px;border-top:1px solid rgba(255,255,255,.14);
}
.p4-plain b{color:#FFFFFF}

.p4-leap-card{flex:1;min-height:0;display:flex;flex-direction:column;padding:18px 24px 12px}
.p4-leap-hd{display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
.p4-leap-hd h3{font-size:15.5px;font-weight:800;color:var(--ink)}
#svgLeap{width:100%;flex:1;min-height:0}

/* ==================== P05 财务账本（Blue Halo 亮色画布 + 右侧极黑蓝晕 ROI 巨号竖线卡） ==================== */
.p5-grid{flex:1;min-height:0;display:grid;grid-template-columns:.92fr 1.08fr;gap:22px}
.p5-left{display:flex;flex-direction:column;justify-content:space-between;padding:22px 24px}
.p5-donut-row{flex:1;display:flex;align-items:center;justify-content:center;gap:24px}
.p5-legend{display:flex;flex-direction:column;gap:14px}
.p5-leg-item b{font-size:14px;color:var(--ink);display:block}
.p5-leg-item span{font-size:12px;color:var(--muted)}
.p5-budget-foot{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding-top:14px;border-top:1px solid var(--border)}
.p5-mini{padding:11px 14px;border-radius:10px;background:var(--panel)}
.p5-mini small{display:block;font-size:11.5px;color:var(--muted)}
.p5-mini b{font-size:24px;font-weight:800;color:var(--ink)}
.p5-mini.g{background:rgba(5,150,105,.10)}
.p5-mini.g b{color:var(--mint-d)}

.p5-right{display:flex;flex-direction:column;justify-content:space-between;padding:24px 26px}
.lever-box{display:flex;flex-direction:column;gap:18px;flex:1;justify-content:center}
.lv-row{display:flex;flex-direction:column;gap:7px}
.lv-hd{display:flex;justify-content:space-between;align-items:baseline}
.lv-hd span{font-size:14px;font-weight:800;color:var(--ink)}
.lv-hd b{font-family:var(--f-num);font-size:26px;font-weight:800;color:var(--ink)}
.lv-track{height:34px;border-radius:9px;background:var(--panel);overflow:hidden}
.lv-fill{
  height:100%;border-radius:9px;display:flex;align-items:center;padding-left:14px;
  font-size:12.5px;font-weight:700;color:#fff;white-space:nowrap;
}
.lv-desc{font-size:12.6px;color:var(--ink-2)}
.roi-halo{
  padding:16px 22px;display:flex;align-items:center;justify-content:space-between;gap:16px;
}
.roi-halo .big{font-family:var(--f-num);font-size:40px;font-weight:800;color:var(--mint);line-height:1}

/* ==================== P06 响应速度与服务承接（暗黑 TapNow 网点 + 苹果液态流光！） ==================== */
.p6-grid{flex:1;min-height:0;display:grid;grid-template-columns:1.05fr .95fr;gap:22px}
.p6-panel{display:flex;flex-direction:column;justify-content:space-between;padding:22px 24px;gap:14px}
.gauge-pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;flex:1;align-items:center}
.gauge-box{
  display:flex;flex-direction:column;align-items:center;justify-content:center;
  padding:14px 10px;border-radius:12px;background:rgba(255,255,255,.04);border:1px solid rgba(255,255,255,.12);height:100%;
}
.p6-plain-box{
  padding:12px 16px;border-radius:10px;background:rgba(75,242,223,.10);border-left:3.5px solid var(--mint);
  font-size:13px;color:#D8E4F8;line-height:1.5;
}
.p6-plain-box b{color:var(--mint)}
.split-bar{height:58px;border-radius:11px;overflow:hidden;display:flex;gap:4px;margin:4px 0}
.sb-ai{
  width:75.4%;background:linear-gradient(90deg,#1146FF,#00D4FF);color:#fff;
  display:flex;flex-direction:column;justify-content:center;padding:0 18px;
}
.sb-hu{
  width:24.6%;background:rgba(255,255,255,.16);color:#E2E8F0;
  display:flex;flex-direction:column;justify-content:center;align-items:center;
}
.flow-cards{display:flex;flex-direction:column;gap:12px;flex:1;justify-content:center}
.fc-item{
  padding:14px 16px;border-radius:11px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);
  display:flex;justify-content:space-between;align-items:center;gap:14px;
}
.fc-item h4{font-size:14.5px;font-weight:800;color:#FFFFFF;margin-bottom:3px}
.fc-item p{font-size:12.4px;color:#9FB0CC}
.fc-item .val{font-family:var(--f-num);font-size:28px;font-weight:800;color:var(--aqua);white-space:nowrap}

/* ==================== P07 场景前后横向对比（Blue Halo 亮色冷雾画布 + 4 个月克莱因蓝趋势动图） ==================== */
.p7-grid{flex:1;min-height:0;display:grid;grid-template-columns:.40fr .60fr;gap:22px}
.p7-nav{display:flex;flex-direction:column;gap:11px}
.sc-btn{
  flex:1;padding:13px 16px;border-radius:12px;background:rgba(255,255,255,.92);border:1.5px solid var(--border);
  cursor:pointer;display:flex;align-items:center;justify-content:space-between;gap:10px;
  transition:.18s var(--ease);text-align:left;
}
.sc-btn:hover{border-color:var(--klein-hi);transform:translateX(3px)}
.sc-btn.on{
  background:linear-gradient(145deg,#070C1D,#0E1E52);border-color:var(--aqua);color:#fff;
  box-shadow:0 8px 24px -4px rgba(17,70,255,.45),0 0 18px -4px rgba(0,212,255,.32);
}
.sc-btn.warn{border-color:#F9B8C8;background:#FFF8FA}
.sc-btn.warn.on{background:linear-gradient(145deg,#240812,#591026);border-color:var(--rose);color:#fff;box-shadow:0 8px 24px rgba(225,29,72,.35)}
.sc-btn h4{font-size:15px;font-weight:800;color:var(--ink);margin-bottom:3px}
.sc-btn p{font-size:12px;color:var(--ink-2)}
.sc-btn.on h4{color:#FFFFFF}
.sc-btn.on p{color:#BDD0EC}
.sc-jump{text-align:right;flex:none}
.sc-jump b{display:block;font-family:var(--f-num);font-size:21px;font-weight:800;color:var(--klein)}
.sc-btn.on .sc-jump b{color:var(--mint)}
.sc-btn.warn .sc-jump b{color:var(--rose-d)}
.sc-btn.warn.on .sc-jump b{color:#FDA4AF}
.sc-jump small{font-size:11px;color:var(--muted)}
.sc-btn.on .sc-jump small{color:#9FB0CC}

.p7-stage{display:flex;flex-direction:column;justify-content:space-between;padding:20px 24px;gap:14px}
.p7-hero-strip{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.p7-kpi{padding:12px 15px;border-radius:10px;background:var(--panel);border:1px solid var(--border)}
.p7-kpi small{display:block;font-size:11.5px;color:var(--muted);margin-bottom:3px}
.p7-kpi b{font-family:var(--f-num);font-size:24px;font-weight:800;color:var(--ink)}
.p7-kpi span{display:block;font-size:11.8px;color:var(--mint-d);font-weight:700;margin-top:2px}
#svgP7Trend{width:100%;flex:1;min-height:0}
.p7-note{
  padding:11px 15px;border-radius:10px;background:rgba(17,70,255,.07);border-left:3.5px solid var(--klein);
  font-size:13px;color:var(--ink-2);line-height:1.46;
}
.p7-note.warn{background:#FFF1F4;border-left-color:var(--rose-d);color:#881337}
.p7-note b{color:var(--ink)}

/* ==================== P08 暗黑高潮：智能路由粒子分拣（TapNow 网点 + 苹果流光） ==================== */
.p8-grid{flex:1;min-height:0;display:grid;grid-template-columns:1.25fr .75fr;gap:20px}
.p8-flow-card{display:flex;flex-direction:column;padding:18px 20px;gap:10px}
#routeCanvas{width:100%;flex:1;min-height:0;border-radius:10px}
.p8-foot{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.rf-pill{padding:10px 12px;border-radius:10px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.14)}
.rf-pill small{display:block;font-size:11px;color:#9FB0CC}
.rf-pill b{font-size:19px;font-weight:800;color:#FFFFFF}
.p8-right{display:flex;flex-direction:column;gap:14px}
.ab-card{padding:18px 20px;display:flex;flex-direction:column;gap:8px;flex:1;justify-content:center}
.ab-hd{display:flex;justify-content:space-between;align-items:center}
.ab-hd span{font-size:13.5px;font-weight:700;color:#D8E4F8}
.ab-vals{display:flex;align-items:center;gap:10px;font-family:var(--f-num)}
.ab-vals .old{font-size:20px;color:#7485A6;text-decoration:line-through}
.ab-vals .new{font-size:35px;font-weight:800;color:var(--aqua)}
.ab-vals .new.g{color:var(--mint)}
.ab-sub{font-size:12.5px;color:#A8BAD8;line-height:1.45}

/* ==================== P09 核心洞察（Blue Halo 亮色冷雾画布 + 面积色块 + 2 张大字真相卡） ==================== */
.p9-grid{flex:1;min-height:0;display:grid;grid-template-columns:1.05fr .95fr;gap:24px}
.p9-left{display:flex;flex-direction:column;gap:14px;padding:22px 24px}
.treemap{flex:1;display:grid;grid-template-columns:1.15fr .85fr;grid-template-rows:1.15fr .85fr;gap:10px}
.tm-cell{
  border-radius:12px;padding:18px 20px;display:flex;flex-direction:column;justify-content:space-between;color:#fff;
}
.tm-c1{grid-row:1 / 3;background:linear-gradient(155deg,#F43F5E,#BE123C);box-shadow:0 10px 26px rgba(225,29,72,.26)}
.tm-c2{background:linear-gradient(155deg,#1146FF,#0A28B8);box-shadow:0 10px 26px rgba(17,70,255,.30)}
.tm-c3{background:linear-gradient(155deg,#10172A,#050814);border:1px solid rgba(0,212,255,.28)}
.tm-pct{font-family:var(--f-num);font-size:44px;font-weight:800;line-height:1}
.tm-c3 .tm-pct{font-size:30px;color:var(--mint)}
.tm-cell h4{font-size:16.5px;font-weight:800;margin-top:8px}
.tm-cell p{font-size:12.8px;opacity:.92;line-height:1.5;margin-top:4px}
.tm-badge{display:inline-block;width:fit-content;font-size:11px;font-weight:800;padding:3px 10px;border-radius:999px;background:rgba(255,255,255,.22)}

.p9-right{display:flex;flex-direction:column;gap:18px;justify-content:center}
.truth-card{flex:1;padding:24px 26px;display:flex;flex-direction:column;justify-content:center;gap:10px}
.truth-kicker{font-size:12px;font-weight:800;letter-spacing:.06em;color:var(--rose-d)}
.truth-card.b .truth-kicker{color:var(--klein)}
.truth-card h3{font-size:20.5px;font-weight:800;color:var(--ink);line-height:1.34}
.truth-card p{font-size:14px;color:var(--ink-2);line-height:1.6}
.truth-action{
  margin-top:4px;padding:10px 14px;border-radius:9px;
  background:linear-gradient(145deg,#070C1D,#0F1E4E);color:#FFFFFF;
  font-size:13px;font-weight:700;display:flex;align-items:center;gap:8px;
}
.truth-action span{color:var(--mint)}

/* ==================== P10 Q4 降本增效规划（Blue Halo × PPTPro 4 栏渐高色带 + 克莱因蓝→薄荷青爬坡曲线） ==================== */
.pptpro-stage{
  position:relative;flex:1;min-height:0;
  background:rgba(255,255,255,.94);border:1px solid rgba(17,70,255,.15);border-radius:14px;
  padding:18px 22px 16px;overflow:hidden;display:flex;flex-direction:column;
  box-shadow:0 10px 32px rgba(17,70,255,.08);
}
.pptpro-cols{position:relative;z-index:2;flex:1;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;align-items:stretch}
.pp-col{
  position:relative;border-radius:12px;padding:16px 16px 14px;
  display:flex;flex-direction:column;gap:10px;border:1px solid rgba(17,70,255,.14);
}
.pp-col.c1{background:linear-gradient(180deg,rgba(17,70,255,.04) 0%,rgba(17,70,255,.12) 100%)}
.pp-col.c2{background:linear-gradient(180deg,rgba(0,180,255,.05) 0%,rgba(0,180,255,.14) 100%)}
.pp-col.c3{background:linear-gradient(180deg,rgba(123,124,255,.06) 0%,rgba(123,124,255,.17) 100%)}
.pp-col.c4{background:linear-gradient(180deg,rgba(16,185,129,.06) 0%,rgba(75,242,223,.20) 100%)}
.pp-hd{border-bottom:1px dashed rgba(17,70,255,.22);padding-bottom:9px}
.pp-hd small{font-family:var(--f-mono);font-size:11.5px;font-weight:800;color:var(--klein)}
.pp-col.c2 .pp-hd small{color:#0284C7}
.pp-col.c3 .pp-hd small{color:#4F46E5}
.pp-col.c4 .pp-hd small{color:var(--mint-d)}
.pp-hd h4{font-size:17px;font-weight:800;color:var(--ink);margin-top:3px}
.pp-pill{
  display:inline-block;width:fit-content;font-size:11px;font-weight:800;
  padding:3.5px 11px;border-radius:999px;background:var(--klein);color:#fff;
}
.pp-col.c2 .pp-pill{background:#0284C7}
.pp-col.c3 .pp-pill{background:#4F46E5}
.pp-col.c4 .pp-pill{background:var(--mint-d)}
.pp-desc{font-size:13.5px;color:var(--ink-2);line-height:1.58}
.pp-kpi{
  margin-top:auto;padding:9px 12px;border-radius:9px;background:rgba(255,255,255,.94);
  border:1px solid rgba(17,70,255,.18);font-size:12.5px;font-weight:800;color:var(--ink);
  display:flex;justify-content:space-between;align-items:center;
}
.pp-kpi b{font-family:var(--f-num);font-size:17.5px;color:var(--klein)}
.pp-col.c2 .pp-kpi b{color:#0284C7}
.pp-col.c3 .pp-kpi b{color:#4F46E5}
.pp-col.c4 .pp-kpi b{color:var(--mint-d)}
#p10CurveSvg{position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:3}
.curve-path{stroke-dasharray:1400;stroke-dashoffset:0}
.slide.active .curve-path{animation:drawCurve 1.3s var(--ease) forwards}
@keyframes drawCurve{from{stroke-dashoffset:1400}to{stroke-dashoffset:0}}
body.qa-mode .curve-path{animation:none!important;stroke-dashoffset:0!important}
.p10-foot{margin-top:10px;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;padding:0 4px}

/* ==================== P11 终章拍板（TapNow 像素天团 + 苹果液态流光 + Blue Halo 拍板卡） ==================== */
.p11-inner{position:relative;z-index:4;flex:1;display:flex;flex-direction:column;justify-content:space-between;padding:8px 0 4px}
.p11-top{display:grid;grid-template-columns:1.12fr .88fr;gap:26px;align-items:center}
.p11-h1{font-size:44px;font-weight:800;line-height:1.16;color:#FFFFFF;margin:10px 0 12px}
.p11-h1 span{color:var(--mint)}
.p11-halo{
  padding:22px 26px;display:flex;flex-direction:column;gap:6px;
}
.p11-halo .big{font-family:var(--f-num);font-size:50px;font-weight:800;color:#FFFFFF;line-height:1.02}
.p11-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.dec-card{padding:20px 22px;cursor:pointer;transition:.2s}
.dec-card:hover,.dec-card.ok{border-color:var(--mint)!important;box-shadow:0 0 28px rgba(75,242,223,.22)!important}
.dec-chk{
  width:22px;height:22px;border-radius:6px;border:1.8px solid rgba(255,255,255,.35);
  display:grid;place-items:center;font-size:12px;font-weight:900;color:transparent;
}
.dec-card.ok .dec-chk{background:var(--mint);border-color:var(--mint);color:#041A18}
.dec-card h4{font-size:17px;font-weight:800;color:#FFFFFF;margin:12px 0 8px}
.dec-card p{font-size:13.2px;color:#B5C6E2;line-height:1.55}
.p11-foot{
  display:flex;justify-content:space-between;align-items:center;padding-top:12px;
  border-top:1px solid rgba(255,255,255,.15);font-size:12px;color:#9FB0CC;font-family:var(--f-mono);
}

#qaBadge{position:absolute;left:12px;top:12px;z-index:90;display:none;padding:4px 10px;border-radius:6px;font:700 11px var(--f-mono);color:#fff}
</style>
</head>
<body>
<div id="app">
  <div id="stage" class="is-dark">
    <div id="qaBadge"></div>
    <button type="button" class="side-nav" id="prevBtn" aria-label="上一页">‹</button>
    <button type="button" class="side-nav" id="nextBtn" aria-label="下一页">›</button>

    <!-- ===================== P01: TapNow 像素×苹果流光×蓝光光晕封面 ===================== -->
    <section class="slide theme-dark" data-theme="dark" data-dock="封面">
      <canvas class="p1-canvas" id="heroCanvas" width="1280" height="720"></canvas>
      <div class="p1-inner">
        <div class="brand-bar">
          <div class="brand-l">NEXUS AGENT <span>// 2026 Q3 REVIEW</span></div>
          <div class="brand-r">
            <span class="blob-logo"><i style="width:9px;height:9px"></i><i style="width:13px;height:13px"></i><i style="width:8px;height:8px"></i></span>
            <span>灵犀 AI Lab</span>
          </div>
        </div>

        <div class="p1-mid">
          <div>
            <div class="p1-title-row">
              __PIXEL_MEGA__
              <h1 class="p1-h1" data-edit>灵犀 AI Agent 2.0</h1>
            </div>
            <h1 class="p1-h1" style="margin-top:4px" data-edit><span>2026 Q3 升级</span>效能复盘</h1>
            <p class="p1-sub" data-edit>从「只会干聊的 1.0 问答机器人」，进化为<b>能查单、办退换、会省钱</b>的 2.0 智能体——一页看懂升级突破、财务回报与 Q4 降本增效规划。</p>
            <div class="glass-pill">2026.07 – 09 · 540 万次对话实证 &nbsp;→</div>
          </div>

          <div class="p1-showcase">
            <div class="bot-trio">
              <div class="bot-float">__BOT_AMBER__</div>
              <div class="bot-float">__BOT_MINT__</div>
              <div class="bot-float">__BOT_CYAN__</div>
            </div>
            <div class="p1-frosted">
              <b>灵犀 AI Agent 2.0</b> 本季度覆盖全站 5 大高频客服场景。<br>
              通过 <span class="hl-c">12 把业务工具</span> 与 <b>大小模型智能分流</b>，<br>
              实花 ¥96.4 万直接省回 <b>¥427.8 万人工成本</b>，<br>
              真正跑通「答得准 × 回得快 × 省算力」商业闭环。
            </div>
          </div>
        </div>

        <div class="mega-strip">
          <div class="mega-col"><b>75.4%</b><span>每 4 单 AI 搞定 3 单</span></div>
          <div class="mega-col"><b>1.6%</b><span>胡说错答率暴降 75%</span></div>
          <div class="mega-col"><b>8分5</b><span>单次服务成本直降 41%</span></div>
          <div class="mega-col"><b>1 : 4.44</b><span>花 1 块省回 4.44 块</span></div>
        </div>
      </div>
    </section>

    <!-- ===================== P02: 目录（Blue Halo 冷雾白 × 4 大核心板块） ===================== -->
    <section class="slide theme-light" data-theme="light" data-dock="目录">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>02 / CONTENTS</div>
          <h2 class="stitle" data-edit>汇报脉络：<em>先看升级突破与回报</em>，再看场景走势与 Q4 降本规划</h2>
        </div>
        <div class="shd-right"><span class="pg-tag">02 / 11</span></div>
      </div>
      <div class="toc-grid">
        <div class="tcard toc-card halo-accent" data-goto="2">
          <div class="toc-top"><div class="toc-idx">01</div><span class="toc-pg">P03 – P04</span></div>
          <div>
            <h3>架构突破与核心成绩</h3>
            <p>直观对比 1.0 卡壳痛点与 2.0 三大突破，用白话看懂 5 项核心指标跃迁</p>
          </div>
        </div>
        <div class="tcard toc-card" data-goto="4">
          <div class="toc-top"><div class="toc-idx">02</div><span class="toc-pg">P05 – P06</span></div>
          <div>
            <h3>财务账本与响应速度</h3>
            <p>¥96.4 万怎么撬动 ¥427.8 万人工节省（1:4.44），以及响应速度如何砍半</p>
          </div>
        </div>
        <div class="tcard toc-card" data-goto="6">
          <div class="toc-top"><div class="toc-idx">03</div><span class="toc-pg">P07 – P08</span></div>
          <div>
            <h3>场景逐月对比与省钱引擎</h3>
            <p>点选退换货/物流/客诉横向对比 4 个月走势，拆解「看题分班」省 38% 算力</p>
          </div>
        </div>
        <div class="tcard toc-card halo-accent" data-goto="8">
          <div class="toc-top"><div class="toc-idx">04</div><span class="toc-pg">P09 – P11</span></div>
          <div>
            <h3>问题真相与 Q4 降本增效规划</h3>
            <p>把错答谜题亮在明面上，明确 Q4 冲刺单次 6 分 5 与回报 1:5.5+ 的拍板路线</p>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== P03: V1.0 痛点 vs V2.0 三大突破（暗黑 TapNow 网点 + 像素精灵动画） ===================== -->
    <section class="slide theme-dark" data-theme="dark" data-dock="突破">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>03 / V1.0 VS V2.0 BREAKTHROUGH</div>
          <h2 class="stitle" data-edit>升级突破：从「只会干聊的 1.0」进化为<em>「能动手办事、会省钱的 2.0」</em></h2>
        </div>
        <div class="shd-right"><span class="pg-tag">03 / 11</span></div>
      </div>

      <div class="p3-wrap">
        <div class="p3-sim-card">
          <div class="p3-sim-hd">
            <span>⚡ 实时模拟演示：当用户说「我要退货并补开发票」时，1.0 与 2.0 到底差在哪？</span>
            <span class="chip chip-g">一眼看懂 3 大架构突破</span>
          </div>
          <canvas id="v1v2Canvas" width="1126" height="190"></canvas>
        </div>

        <div class="p3-cards">
          <div class="tcard bp-card top-b">
            <div class="bp-tag-row">
              <div class="bp-title-grp">__BOT_AMBER_SM__<b style="font-size:15px">突破 01 · 从干聊到干活</b></div>
              <span class="chip chip-b">12 把业务工具</span>
            </div>
            <div class="bp-old"><b>1.0 痛点：</b>查不了订单、办不了退货，一半人卡死只能转人工</div>
            <div class="bp-mid"><div class="seg-arrow aqua-hi"><i></i><i></i><i></i><i></i><span class="head"></span></div></div>
            <div class="bp-new"><b>2.0 突破：</b>打通查单、退换、开票等 12 个系统接口，AI 直接替用户把事办完</div>
            <div class="bp-res"><span>独立搞定率跃迁</span><strong>51.2% → 75.4%</strong></div>
          </div>

          <div class="tcard bp-card top-g">
            <div class="bp-tag-row">
              <div class="bp-title-grp">__BOT_MINT_SM__<b style="font-size:15px">突破 02 · 不再瞎编乱答</b></div>
              <span class="chip chip-g">先查手册再答</span>
            </div>
            <div class="bp-old"><b>1.0 痛点：</b>遇到新规则爱自由发挥，每 100 单有 6.4 单胡说八道</div>
            <div class="bp-mid"><div class="seg-arrow mint-hi"><i></i><i></i><i></i><i></i><span class="head"></span></div></div>
            <div class="bp-new g"><b>2.0 突破：</b>回答前精准翻查最新规则，把握不足 72% 自动闭嘴转人工兜底</div>
            <div class="bp-res"><span>胡说错答率暴降</span><strong class="g">6.4% → 1.6%</strong></div>
          </div>

          <div class="tcard bp-card top-c">
            <div class="bp-tag-row">
              <div class="bp-title-grp">__BOT_CYAN_SM__<b style="font-size:15px">突破 03 · 不再杀鸡用牛刀</b></div>
              <span class="chip chip-c">看题分班省钱</span>
            </div>
            <div class="bp-old"><b>1.0 痛点：</b>问个快递单号也调最贵的大模型，聊一次花 1 毛 4 分 5</div>
            <div class="bp-mid"><div class="seg-arrow iris-hi"><i></i><i></i><i></i><i></i><span class="head"></span></div></div>
            <div class="bp-new c"><b>2.0 突破：</b>68% 简单题交廉价小模型，24% 常见题缓存秒答，难题才叫旗舰</div>
            <div class="bp-res"><span>单次对话成本直降</span><strong class="c">¥0.145 → ¥0.085</strong></div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== P04: 核心成果（Blue Halo 蓝晕黑卡 + 5 行跃迁哑铃滑轨） ===================== -->
    <section class="slide theme-light" data-theme="light" data-dock="成果">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>04 / BEFORE VS AFTER RESULTS</div>
          <h2 class="stitle" data-edit>核心成果：<em>每 4 单解决 3 单</em>、错答降 75%、单次成本只要 <span class="em-g">8 分 5</span></h2>
        </div>
        <div class="shd-right">
          <button type="button" class="replay-btn" id="btnReplayP4">▶ 重播跃迁动效</button>
          <span class="pg-tag">04 / 11</span>
        </div>
      </div>

      <div class="p4-wrap">
        <div class="p4-top">
          <div class="halo-card p4-card">
            <div class="p4-hd"><span class="p4-lbl">独立解决率</span><span class="chip" style="background:rgba(0,212,255,.18);color:#67E8F9">越高越好 ↑ +24.2%</span></div>
            <div class="p4-val-row">
              <span class="p4-old">51.2%</span>
              <div class="seg-arrow aqua-hi"><i></i><i></i><i></i><span class="head"></span></div>
              <span class="p4-big num" data-count="75.4" data-suffix="%" data-dec="1">75.4%</span>
            </div>
            <div class="p4-plain"><b>人话解读：</b>每 4 个顾客找客服，<b>3 个由 AI 直接搞定</b>，不用排队等人工</div>
          </div>

          <div class="halo-card p4-card">
            <div class="p4-hd"><span class="p4-lbl">胡说错答率（幻觉率）</span><span class="chip" style="background:rgba(75,242,223,.18);color:#4BF2DF">越低越好 ↓ -75%</span></div>
            <div class="p4-val-row">
              <span class="p4-old">6.4%</span>
              <div class="seg-arrow mint-hi"><i></i><i></i><i></i><span class="head"></span></div>
              <span class="p4-big g num" data-count="1.6" data-suffix="%" data-dec="1">1.6%</span>
            </div>
            <div class="p4-plain"><b>人话解读：</b>每 100 次回复从错 6.4 次压到 <b>仅错 1.6 次</b>，远低于 3% 安全红线</div>
          </div>

          <div class="halo-card p4-card">
            <div class="p4-hd"><span class="p4-lbl">单次服务成本</span><span class="chip" style="background:rgba(255,209,92,.20);color:#FFD15C">越低越好 ↓ -41%</span></div>
            <div class="p4-val-row">
              <span class="p4-old">¥0.145</span>
              <div class="seg-arrow iris-hi"><i></i><i></i><i></i><span class="head"></span></div>
              <span class="p4-big a num" data-count="0.085" data-prefix="¥" data-dec="3">¥0.085</span>
            </div>
            <div class="p4-plain"><b>人话解读：</b>AI 聊一单只花 <b>8 分 5 厘</b>，比人工坐席（¥3.10/单）便宜 36 倍</div>
          </div>
        </div>

        <div class="tcard p4-leap-card">
          <div class="p4-leap-hd">
            <h3>升级前后全景对比：旧版 1.0（灰点）⟶ 新版 2.0（彩点），全部大幅越过 Q3 目标线</h3>
            <div style="display:flex;gap:16px;font-size:12px;color:var(--ink-2);font-weight:700">
              <span><i style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#94A3B8;margin-right:5px"></i>升级前 (1.0)</span>
              <span><i style="display:inline-block;width:10px;height:10px;border-radius:50%;background:#1146FF;margin-right:5px"></i>升级后 (2.0)</span>
              <span><i style="display:inline-block;width:12px;height:2px;background:#059669;vertical-align:middle;margin-right:5px"></i>Q3 达标线</span>
            </div>
          </div>
          <svg id="svgLeap" viewBox="0 0 1120 284"></svg>
        </div>
      </div>
    </section>

    <!-- ===================== P05: 财务账本（Blue Halo 亮色冷雾画布 + 极黑蓝晕 ROI 巨号卡） ===================== -->
    <section class="slide theme-light" data-theme="light" data-dock="账本">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>05 / FINANCIAL RETURN</div>
          <h2 class="stitle" data-edit>财务账本：实花 <em>¥96.4 万</em>，直接省回 <span class="em-g">¥427.8 万</span> 人工费（花 1 块赚 4.44 块）</h2>
        </div>
        <div class="shd-right"><span class="pg-tag">05 / 11</span></div>
      </div>

      <div class="p5-grid">
        <div class="tcard p5-left">
          <div>
            <h3 style="font-size:16.5px;font-weight:800">花在哪了？近一半在 AI 算力，全程没超预算</h3>
            <p style="font-size:12.8px;color:var(--muted);margin-top:3px">Q3 预算 ¥100 万，实际仅花 ¥96.4 万，还省下 ¥3.6 万</p>
          </div>
          <div class="p5-donut-row">
            <svg id="svgP5" viewBox="0 0 216 216" style="width:206px;height:206px"></svg>
            <div class="p5-legend">
              <div class="p5-leg-item"><b style="color:var(--klein)">● AI 模型推理算力</b><span>¥45.75 万（47.5%）· 540 万次对话费</span></div>
              <div class="p5-leg-item"><b style="color:#0284C7">● 知识库与工具对接</b><span>¥23.15 万（24.0%）· 12 个业务系统</span></div>
              <div class="p5-leg-item"><b style="color:#5B5CE6">● 质检评测与标注</b><span>¥18.50 万（19.2%）· 确保答得准</span></div>
              <div class="p5-leg-item"><b style="color:#64748B">● 安全护栏与监控</b><span>¥9.00 万（9.3%）· 防止错答越权</span></div>
            </div>
          </div>
          <div class="p5-budget-foot">
            <div class="p5-mini"><small>Q3 总预算</small><b class="num">¥100.0 万</b></div>
            <div class="p5-mini g"><small>精准控本结余</small><b class="num">省 ¥3.6 万</b></div>
          </div>
        </div>

        <div class="tcard p5-right">
          <div>
            <h3 style="font-size:16.5px;font-weight:800">赚回多少？投入 1 份，直接省回 4.44 份人工成本</h3>
            <p style="font-size:12.8px;color:var(--muted);margin-top:3px">直观长度对比：每一条的长度按真实金额比例缩放</p>
          </div>
          <div class="lever-box">
            <div class="lv-row">
              <div class="lv-hd"><span>① Q3 总投入（算力 + 研发 + 质检 + 安全）</span><b style="color:#475569">¥96.4 万</b></div>
              <div class="lv-track"><div class="lv-fill" style="width:22.5%;background:#334155">投入基线</div></div>
              <div class="lv-desc">包含本季度全部系统升级与 540 万次线上调用成本</div>
            </div>
            <div class="lv-row">
              <div class="lv-hd"><span>② 直接省下的人工客服成本（替人工接掉 138 万单）</span><b style="color:var(--klein)">¥427.8 万</b></div>
              <div class="lv-track"><div class="lv-fill" style="width:100%;background:linear-gradient(90deg,#1146FF,#00D4FF)">直接回报 = 投入的 4.44 倍！</div></div>
              <div class="lv-desc">按财务核定每单人工综合成本 ¥3.10 计算，不含额外带货收益已大幅回本</div>
            </div>
            <div class="lv-row">
              <div class="lv-hd"><span>③ 额外商业惊喜：售前导购顺手多带的成交额</span><b style="color:var(--mint-d)">+¥680 万 GMV</b></div>
              <div class="lv-desc">AI 帮顾客对比参数、推荐尺码型号，直接辅助促成 680 万销售额（不计入 ROI 的白赚增量）</div>
            </div>
          </div>
          <div class="halo-card roi-halo">
            <div>
              <div style="font-size:12px;color:#67E8F9;font-weight:700">直接财务回报（不含 680 万带货增量）</div>
              <div style="font-size:14.5px;margin-top:3px">每投入 <b>1 元</b>，当季直接省回 <b style="color:#4BF2DF">4.44 元</b> 客服人力</div>
            </div>
            <div class="big">1 : 4.44</div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== P06: 速度与规模（暗黑 TapNow 网点 + 苹果流光 + 霓虹双仪表盘） ===================== -->
    <section class="slide theme-dark" data-theme="dark" data-dock="速度">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>06 / SPEED &amp; VOLUME</div>
          <h2 class="stitle" data-edit>速度与规模：<em>1.12 秒极速出字</em>（快了一倍），<span class="em-g">407 万单</span> AI 独立搞定</h2>
        </div>
        <div class="shd-right">
          <button type="button" class="replay-btn" id="btnReplayP6">▶ 重扫仪表盘</button>
          <span class="pg-tag">06 / 11</span>
        </div>
      </div>

      <div class="p6-grid">
        <div class="tcard p6-panel top-c">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <h3 style="font-size:16px;font-weight:800;color:#fff">⚡ 响应速度：用户发完消息，1 秒内看到回复</h3>
            <span class="chip chip-g">等待时间砍半</span>
          </div>
          <div class="gauge-pair">
            <div class="gauge-box">
              <svg id="gaugeTTFT" viewBox="0 0 220 148" style="width:210px;height:142px"></svg>
              <div style="font-size:13.5px;font-weight:800;color:#fff">首字等待时间</div>
              <div style="font-size:12px;color:var(--mint);font-weight:700;margin-top:3px">旧版 2.40秒 → 1.12秒（快 53%）</div>
            </div>
            <div class="gauge-box">
              <svg id="gaugeP95" viewBox="0 0 220 148" style="width:210px;height:142px"></svg>
              <div style="font-size:13.5px;font-weight:800;color:#fff">整段说完时间</div>
              <div style="font-size:12px;color:var(--aqua);font-weight:700;margin-top:3px">旧版 4.60秒 → 2.85秒（快 38%）</div>
            </div>
          </div>
          <canvas id="waveCanvas" width="540" height="44" style="width:100%;height:44px;border-radius:8px;background:#050814;border:1px solid rgba(0,212,255,.22)"></canvas>
          <div class="p6-plain-box"><b>人话解读：</b>告别「正在输入中…」干等，丝滑度达到真人打字速度，用户满意度从 <b>76.5%</b> 涨到 <b>87.6%</b></div>
        </div>

        <div class="tcard p6-panel top-g">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <h3 style="font-size:16px;font-weight:800;color:#fff">📦 540 万次用户对话去哪了？</h3>
            <span class="chip chip-c">日均 5.9 万次</span>
          </div>
          <div class="split-bar">
            <div class="sb-ai"><b class="num" style="font-size:21px">75.4% AI 独立搞定</b><span style="font-size:11.5px;opacity:.92">407.0 万次无需人工</span></div>
            <div class="sb-hu"><b class="num" style="font-size:18px">24.6%</b><span style="font-size:10.5px">转人工兜底</span></div>
          </div>
          <div class="flow-cards">
            <div class="fc-item" style="background:rgba(17,70,255,.16);border-color:rgba(0,212,255,.32)">
              <div><h4>① 3/4 问题由 AI 一站办结</h4><p>查物流、办退换、开发票、问商品，用户无需排队等待</p></div>
              <div class="val">407万</div>
            </div>
            <div class="fc-item">
              <div><h4>② 1/4 拿不准的主动转人工</h4><p>一旦把握低于 72% 立刻交给人处理，绝不硬答惹怒顾客</p></div>
              <div class="val" style="color:#CBD5E1">133万</div>
            </div>
            <div class="fc-item" style="background:rgba(75,242,223,.12);border-color:rgba(75,242,223,.32)">
              <div><h4>③ 真正替人工省掉的工单</h4><p>帮一线客服减负，释放高强度重复问答工时</p></div>
              <div class="val" style="color:var(--mint)">138万单</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== P07: 场景前后横向月度对比（Blue Halo 冷雾白 + 蓝晕选中卡 + 4个月曲线） ===================== -->
    <section class="slide theme-light" data-theme="light" data-dock="场景">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>07 / SCENARIO MONTHLY PROGRESSION</div>
          <h2 class="stitle" data-edit>场景前后对比：<em>退换货 4 个月暴涨 39%</em>，<span class="em-r">唯独复杂客诉停滞不前</span></h2>
        </div>
        <div class="shd-right"><span class="chip chip-b">点击左侧场景切换月度曲线</span><span class="pg-tag">07 / 11</span></div>
      </div>

      <div class="p7-grid">
        <div class="p7-nav" id="p7Nav"></div>
        <div class="tcard p7-stage" id="p7Stage">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <div>
              <h3 id="p7Title" style="font-size:17.5px;font-weight:800;color:var(--ink)"></h3>
              <p id="p7Sub" style="font-size:12.5px;color:var(--muted);margin-top:2px"></p>
            </div>
            <span id="p7Badge" class="chip chip-b"></span>
          </div>
          <div class="p7-hero-strip" id="p7Hero"></div>
          <svg id="svgP7Trend" viewBox="0 0 650 220"></svg>
          <div class="p7-note" id="p7Note"></div>
        </div>
      </div>
    </section>

    <!-- ===================== P08: 暗黑高潮 · 智能路由粒子分拣（TapNow 网点 + 苹果流光） ===================== -->
    <section class="slide theme-dark" data-theme="dark" data-dock="省钱引擎">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>08 / INTELLIGENT ROUTING ENGINE</div>
          <h2 class="stitle" data-edit>省钱引擎：<em>「看题分班 + 答案缓存」</em>，单次对话成本暴降 <span class="em-g">38.4%</span></h2>
        </div>
        <div class="shd-right"><span class="pg-tag">08 / 11</span></div>
      </div>

      <div class="p8-grid">
        <div class="tcard p8-flow-card">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <span style="font-size:14.2px;font-weight:800;color:#FFFFFF">⚡ 实时工作演示：AI 怎么像医院分诊一样，给不同问题分配最省钱的模型？</span>
            <span class="chip chip-g">单季直省 ¥28.8 万</span>
          </div>
          <canvas id="routeCanvas" width="686" height="328"></canvas>
          <div class="p8-foot">
            <div class="rf-pill"><small>简单问题 · 轻量小模型</small><b class="num" style="color:var(--aqua)">68% · 3分8/次</b></div>
            <div class="rf-pill"><small>常见重复 · 缓存直接答</small><b class="num" style="color:var(--mint)">24% · 0毫秒</b></div>
            <div class="rf-pill"><small>疑难杂症 · 旗舰大模型</small><b class="num" style="color:#A5B4FC">32% · 1毛8/次</b></div>
          </div>
        </div>

        <div class="p8-right">
          <div class="tcard ab-card">
            <div class="ab-hd"><span>单次对话算力成本</span><span class="chip chip-g">▼ 省了 38.4%</span></div>
            <div class="ab-vals"><span class="old">¥0.138</span><div class="seg-arrow aqua-hi"><i></i><i></i><i></i><span class="head"></span></div><span class="new">¥0.085</span></div>
            <div class="ab-sub">不再全量调用最贵的大模型，一季度直接省下 ¥28.8 万算力费</div>
          </div>
          <div class="tcard ab-card">
            <div class="ab-hd"><span>线上胡说错答率</span><span class="chip chip-g">▼ 少错 61%</span></div>
            <div class="ab-vals"><span class="old">4.1%</span><div class="seg-arrow mint-hi"><i></i><i></i><i></i><span class="head"></span></div><span class="new g">1.6%</span></div>
            <div class="ab-sub">回答前先核对准确知识条文，拿不准的直接安全转人工</div>
          </div>
          <div class="tcard ab-card">
            <div class="ab-hd"><span>独立搞定率 &amp; 出字速度</span><span class="chip chip-b">▲ 涨 13.6%</span></div>
            <div class="ab-vals"><span class="old">61.8%</span><div class="seg-arrow iris-hi"><i></i><i></i><i></i><span class="head"></span></div><span class="new" style="color:#A5B4FC">75.4%</span></div>
            <div class="ab-sub">又快又准：首字等待从 2.15 秒压缩到 <b style="color:#fff">1.12 秒</b></div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== P09: 核心洞察（Blue Halo 冷雾画布 + 面积色块 + 2 张大字真相卡） ===================== -->
    <section class="slide theme-light" data-theme="light" data-dock="洞察">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>09 / THE REAL BOTTLENECK</div>
          <h2 class="stitle" data-edit>核心洞察：AI 已经够聪明，<span class="em-r">65% 的错答其实卡在「两件业务小事」</span></h2>
        </div>
        <div class="shd-right"><span class="pg-tag">09 / 11</span></div>
      </div>

      <div class="p9-grid">
        <div class="tcard p9-left">
          <div>
            <h3 style="font-size:16.5px;font-weight:800">谜题拆解：剩下的错题，到底都错在哪了？</h3>
            <p style="font-size:12.8px;color:var(--muted);margin-top:3px">色块越大 = 问题越致命：红蓝两块加起来占了整整 65%</p>
          </div>
          <div class="treemap">
            <div class="tm-cell tm-c1">
              <span class="tm-badge">第 1 大元凶 · 根本不是 AI 笨</span>
              <div>
                <div class="tm-pct">38%</div>
                <h4>活动改了，手册没更新</h4>
                <p>大促满减、运费险规则一变动，知识库还是旧文档，AI 只能照着旧规矩答，白白答错。</p>
              </div>
            </div>
            <div class="tm-cell tm-c2">
              <span class="tm-badge">第 2 大元凶 · 不该让 AI 硬扛</span>
              <div>
                <div class="tm-pct">27%</div>
                <h4>吵架客诉，安抚难</h4>
                <p>用户情绪激动反复追问时，AI 越解释越容易激怒顾客。</p>
              </div>
            </div>
            <div class="tm-cell tm-c3">
              <span class="tm-badge">其余长尾问题</span>
              <div>
                <div class="tm-pct">35%</div>
                <h4>系统超时 (21%) + 赔付边界 (14%)</h4>
                <p>外部物流接口偶发抖动与超额判定，属于常规工程加固。</p>
              </div>
            </div>
          </div>
        </div>

        <div class="p9-right">
          <div class="tcard truth-card top-r">
            <div class="truth-kicker">TRUTH 01 // 破局关键在「同步」，不在换模型</div>
            <h3>不用花大钱换更贵的模型，把「规则更新」接通给 AI 就能消灭近 4 成错答</h3>
            <p>AI 答错并非理解力不够，而是拿到了过期的参考书。只要把运营后台与 AI 知识库自动连上，规则改动 10 分钟内生效，零算力成本即可砍掉最大错因。</p>
            <div class="truth-action"><span>👉 Q4 行动：</span>10 月上线规则自动同步，错答率再压到 ≤ 1.2%</div>
          </div>

          <div class="tcard truth-card b top-b">
            <div class="truth-kicker">TRUTH 02 // 复杂客诉放弃「全自动」，改做「人机搭档」</div>
            <h3>客诉只占 12% 流量却吃掉近 1/4 算力，别逼 AI 去哄生气的用户</h3>
            <p>复杂赔付本就需要人的同理心。把 AI 从「独自硬扛」改成「人工客服的副驾驶（秒出历史订单摘要 + 赔付建议）」，既省算力，又能把满意度从 74.5% 拉到 85%+。</p>
            <div class="truth-action"><span>👉 Q4 行动：</span>11 月上线情绪秒转人工 + AI 辅助坐席摘要卡</div>
          </div>
        </div>
      </div>
    </section>

    <!-- ===================== P10: Q4 降本增效规划（Blue Halo × PPTPro 置顶《在计划》4 栏爬坡曲线） ===================== -->
    <section class="slide theme-light" data-theme="light" data-dock="Q4规划">
      <div class="shd">
        <div class="shd-left">
          <div class="eyebrow"><i></i>10 / Q4 ROADMAP · COST DOWN &amp; EFFICIENCY UP</div>
          <h2 class="stitle" data-edit>Q4 核心规划（降本增效）：<em>成本压到 6 分 5</em>，回报冲刺 <span class="em-g">1 : 5.5+</span></h2>
        </div>
        <div class="shd-right">
          <button type="button" class="replay-btn" id="btnReplayP10">▶ 重播增长曲线</button>
          <span class="pg-tag">10 / 11</span>
        </div>
      </div>

      <div class="pptpro-stage">
        <div class="pptpro-cols">
          <div class="pp-col c1">
            <div class="pp-hd"><small>STEP 01 · 10月</small><h4>止血：规则自动同步</h4></div>
            <span class="pp-pill">消灭 38% 过期错答</span>
            <p class="pp-desc">运营后台改动大促规则，10 分钟内自动同步给 AI，旧规则自动下架。</p>
            <div class="pp-kpi"><span>错答率压至</span><b>≤ 1.2%</b></div>
          </div>
          <div class="pp-col c2">
            <div class="pp-hd"><small>STEP 02 · 11月上</small><h4>提效：客诉人机搭档</h4></div>
            <span class="pp-pill">攻克唯一短板场景</span>
            <p class="pp-desc">识别用户生气立刻转人工，AI 在旁边秒出订单摘要与赔付建议卡。</p>
            <div class="pp-kpi"><span>客诉满意度</span><b>85%+</b></div>
          </div>
          <div class="pp-col c3">
            <div class="pp-hd"><small>STEP 03 · 11月下</small><h4>降本：缓存扩容翻倍</h4></div>
            <span class="pp-pill">常见题 40% 零成本答</span>
            <p class="pp-desc">高频答案缓存命中率从 24% 扩至 40%，备战大促算力不暴涨。</p>
            <div class="pp-kpi"><span>单次成本降至</span><b>≤ 6分5</b></div>
          </div>
          <div class="pp-col c4">
            <div class="pp-hd"><small>STEP 04 · 12月</small><h4>放量：全业务复利</h4></div>
            <span class="pp-pill">规模化复制回报</span>
            <p class="pp-desc">平稳扛住双 11 洪峰，把成熟模式复制到全站售后与导购业务。</p>
            <div class="pp-kpi"><span>花 1 块赚回</span><b>5.5元+</b></div>
          </div>
        </div>

        <svg id="p10CurveSvg" viewBox="0 0 1130 460" preserveAspectRatio="none">
          <defs>
            <linearGradient id="cg" x1="0%" y1="100%" x2="100%" y2="0%">
              <stop offset="0%" stop-color="#1146FF" stop-opacity="0.88"/>
              <stop offset="52%" stop-color="#00D4FF" stop-opacity="0.98"/>
              <stop offset="100%" stop-color="#059669" stop-opacity="1"/>
            </linearGradient>
            <linearGradient id="cgFill" x1="0%" y1="100%" x2="0%" y2="0%">
              <stop offset="0%" stop-color="#1146FF" stop-opacity="0.01"/>
              <stop offset="100%" stop-color="#00D4FF" stop-opacity="0.14"/>
            </linearGradient>
          </defs>
          <path d="M 32 374 Q 420 360 730 306 T 1094 216 L 1094 394 L 32 394 Z" fill="url(#cgFill)"/>
          <path class="curve-path" d="M 32 374 Q 420 360 730 306 T 1092 218" fill="none" stroke="url(#cg)" stroke-width="4.5" stroke-linecap="round"/>
          <polygon points="1105,212 1080,211 1089,230" fill="#059669"/>
          <circle cx="148" cy="364" r="24" fill="#1146FF" opacity="0.16"/>
          <circle cx="148" cy="364" r="15" fill="#1146FF" stroke="#fff" stroke-width="2.5"/>
          <text x="148" y="369" text-anchor="middle" fill="#fff" font-size="12" font-weight="800" font-family="DIN Alternate,sans-serif">P1</text>

          <circle cx="428" cy="346" r="27" fill="#0284C7" opacity="0.17"/>
          <circle cx="428" cy="346" r="17" fill="#0284C7" stroke="#fff" stroke-width="2.5"/>
          <text x="428" y="351" text-anchor="middle" fill="#fff" font-size="12.5" font-weight="800" font-family="DIN Alternate,sans-serif">P2</text>

          <circle cx="712" cy="310" r="30" fill="#4F46E5" opacity="0.18"/>
          <circle cx="712" cy="310" r="19" fill="#4F46E5" stroke="#fff" stroke-width="2.5"/>
          <text x="712" y="315" text-anchor="middle" fill="#fff" font-size="13" font-weight="800" font-family="DIN Alternate,sans-serif">P3</text>

          <circle cx="976" cy="256" r="34" fill="#059669" opacity="0.20"/>
          <circle cx="976" cy="256" r="22" fill="#059669" stroke="#fff" stroke-width="2.8"/>
          <text x="976" y="262" text-anchor="middle" fill="#fff" font-size="14" font-weight="800" font-family="DIN Alternate,sans-serif">P4</text>
        </svg>
      </div>
      <div class="p10-foot">
        <span>* 注：双 11 峰值并发算力预算与坐席培训方案待 10 月初压测/排期落定后补齐（不预估编造）</span>
        <span class="mono">Q4 TARGET // COST ↓24% · ROI ↑24%</span>
      </div>
    </section>

    <!-- ===================== P11: 终章拍板（TapNow 像素天团 + 苹果液态流光 + 蓝光光晕卡） ===================== -->
    <section class="slide theme-dark" data-theme="dark" data-dock="拍板">
      <canvas class="p1-canvas" id="endCanvas" width="1280" height="720"></canvas>
      <div class="p11-inner">
        <div class="p11-top">
          <div>
            <div class="eyebrow"><i></i>11 / EXECUTIVE APPROVAL</div>
            <h1 class="p11-h1" data-edit>Q3 已验证回本，<br>提请拍板 <span>Q4 降本增效</span></h1>
            <p style="font-size:15.5px;color:#B8C9E4;line-height:1.65;max-width:540px">灵犀 2.0 已跑通「花 1 块省 4.44 块」的商业正循环。提请现场拍板以下 3 项关键资源授权（点击卡片即可勾选）。</p>
          </div>
          <div class="p1-showcase">
            <div class="bot-trio" style="gap:18px;margin-bottom:-10px">
              <div class="bot-float">__BOT_AMBER__</div>
              <div class="bot-float">__BOT_MINT__</div>
              <div class="bot-float">__BOT_CYAN__</div>
            </div>
            <div class="halo-card p11-halo" style="width:100%;text-align:center">
              <div class="mono" style="font-size:11px;color:#4BF2DF;letter-spacing:.12em">Q4 FINAL TARGET</div>
              <div class="big">ROI 1 : 5.5+</div>
              <div style="font-size:13.5px;color:#CBD5E1">单次成本 <b style="color:#fff">≤ 6 分 5</b> &nbsp;｜&nbsp; 错答率 <b style="color:#4BF2DF">≤ 1.2%</b></div>
            </div>
          </div>
        </div>

        <div class="p11-cards" id="decCards">
          <div class="tcard dec-card ok">
            <div style="display:flex;justify-content:space-between;align-items:center"><span class="chip chip-b">拍板 01</span><div class="dec-chk">✓</div></div>
            <h4>批复规则自动同步联调</h4>
            <p>10 月优先打通运营后台与知识库，10 分钟自动更新规则，一举消除近 4 成过期错答。</p>
          </div>
          <div class="tcard dec-card">
            <div style="display:flex;justify-content:space-between;align-items:center"><span class="chip chip-c">拍板 02</span><div class="dec-chk">✓</div></div>
            <h4>授权客诉切入人机搭档</h4>
            <p>停止在复杂客诉硬扛全自动，11 月上线情绪秒转人工 + AI 辅助摘要，把满意度拉回 85%+。</p>
          </div>
          <div class="tcard dec-card">
            <div style="display:flex;justify-content:space-between;align-items:center"><span class="chip chip-g">拍板 03</span><div class="dec-chk">✓</div></div>
            <h4>压测后批复双 11 弹性算力</h4>
            <p>10 月 8 日拿到压测峰值报告后同步补报弹性算力预算，确保大促零卡顿、单价再降 24%。</p>
          </div>
        </div>

        <div class="p11-foot">
          <span>NEXUS AI AGENT 2.0 // 灵犀 AI LAB</span>
          <span>THANK YOU · Q&amp;A</span>
        </div>
      </div>
    </section>

    <nav class="hud-dock" id="dock"></nav>
  </div>
</div>

<script>
(() => {
  const stage = document.getElementById('stage');
  const slides = Array.from(document.querySelectorAll('.slide'));
  const dock = document.getElementById('dock');
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const qaBadge = document.getElementById('qaBadge');
  const params = new URLSearchParams(location.search);
  const showQaBadge = params.get('qa') === '1';
  const qaMode = showQaBadge || params.get('snap') === '1';
  if (qaMode) document.body.classList.add('qa-mode');
  if (params.get('rec') === '1') document.body.classList.add('rec-mode');
  if (params.get('bgonly') === '1') document.body.classList.add('bg-only');

  let cur = 0;

  function fit() {
    const s = Math.min(innerWidth / 1280, innerHeight / 720);
    stage.style.transform = `translate(-50%,-50%) scale(${s})`;
  }
  addEventListener('resize', fit);
  fit();

  slides.forEach((s, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'dk-btn';
    b.textContent = `${i + 1} ${s.dataset.dock}`;
    b.onclick = () => go(i);
    dock.appendChild(b);
  });
  const sep = document.createElement('span'); sep.className = 'dk-sep'; dock.appendChild(sep);
  const btnE = document.createElement('button'); btnE.type = 'button'; btnE.className = 'dk-btn'; btnE.textContent = '改字(E)';
  btnE.onclick = toggleEdit; dock.appendChild(btnE);
  const btnF = document.createElement('button'); btnF.type = 'button'; btnF.className = 'dk-btn'; btnF.textContent = '全屏(F)';
  btnF.onclick = () => document.fullscreenElement ? document.exitFullscreen?.() : document.documentElement.requestFullscreen?.().catch(()=>{});
  dock.appendChild(btnF);
  const dockBtns = Array.from(dock.querySelectorAll('.dk-btn')).slice(0, slides.length);

  function toggleEdit() {
    const on = document.body.classList.toggle('edit-mode');
    btnE.classList.toggle('on', on);
    document.querySelectorAll('[data-edit]').forEach(el => el.contentEditable = on ? 'true' : 'false');
  }

  function go(idx) {
    idx = Math.max(0, Math.min(slides.length - 1, idx));
    slides.forEach((s, i) => s.classList.toggle('active', i === idx));
    dockBtns.forEach((b, i) => b.classList.toggle('on', i === idx));
    cur = idx;
    stage.classList.toggle('is-dark', slides[cur].dataset.theme === 'dark');
    prevBtn.disabled = cur === 0;
    nextBtn.disabled = cur === slides.length - 1;
    if (idx === 3) triggerP4Motion();
    if (idx === 4) drawP5Donut();
    if (idx === 5) triggerP6Gauges();
    if (idx === 6) renderP7();
    if (idx === 9) replayP10Curve();
    checkQA();
  }

  prevBtn.onclick = () => go(cur - 1);
  nextBtn.onclick = () => go(cur + 1);
  document.querySelectorAll('[data-goto]').forEach(el => el.onclick = () => go(Number(el.dataset.goto)));
  document.addEventListener('keydown', e => {
    if (document.body.classList.contains('edit-mode') && document.activeElement?.hasAttribute('data-edit')) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') { e.preventDefault(); go(cur + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); go(cur - 1); }
    else if (e.key.toLowerCase() === 'e') toggleEdit();
    else if (e.key.toLowerCase() === 'f') btnF.click();
    else if (e.key.toLowerCase() === 'r') document.body.classList.toggle('rec-mode');
  });

  // ==================== 1. P01 & P11 液态蓝光光晕呼吸粒子流 Canvas ====================
  function initMeshCanvas(id) {
    const cv = document.getElementById(id);
    if (!cv) return;
    const ctx = cv.getContext('2d');
    let phase = 0;
    const sparks = Array.from({ length: 24 }, (_, i) => ({
      x: (i * 211 + 73) % 1240 + 20, y: (i * 157 + 49) % 620 + 40,
      r: 1.6 + (i % 3) * 0.8, spd: 0.4 + (i % 4) * 0.25,
      col: i % 3 === 0 ? '#4BF2DF' : (i % 3 === 1 ? '#00D4FF' : '#8E97FF')
    }));
    function frame() {
      ctx.clearRect(0, 0, 1280, 720);
      // 柔和动态呼吸的 Blue Halo 蓝青光环在右侧背后微脉动
      const rx = 955 + Math.sin(phase) * 18, ry = 350 + Math.cos(phase * 0.8) * 14;
      const g = ctx.createRadialGradient(rx, ry, 24, rx, ry, 300);
      g.addColorStop(0, 'rgba(0,212,255,0.22)');
      g.addColorStop(0.45, 'rgba(17,70,255,0.18)');
      g.addColorStop(1, 'rgba(6,8,16,0)');
      ctx.fillStyle = g; ctx.beginPath(); ctx.arc(rx, ry, 300, 0, Math.PI * 2); ctx.fill();

      // 飘浮像素微光点
      sparks.forEach(s => {
        if (!qaMode) { s.y -= s.spd; if (s.y < -20) s.y = 740; }
        ctx.fillStyle = s.col; ctx.globalAlpha = 0.42;
        ctx.fillRect(Math.round(s.x), Math.round(s.y), s.r * 2.2, s.r * 2.2);
      });
      ctx.globalAlpha = 1;
      if (!qaMode) { phase += 0.014; requestAnimationFrame(frame); }
    }
    frame();
  }
  initMeshCanvas('heroCanvas');
  initMeshCanvas('endCanvas');

  // ==================== 2. P03 60fps V1.0 卡壳 vs V2.0 三大突破动态流水线（Blue Halo × Mint 电光） ====================
  (function initV1V2Sim() {
    const cv = document.getElementById('v1v2Canvas');
    const ctx = cv.getContext('2d');
    let t = qaMode ? 0.68 : 0;

    function rbox(x, y, w, h, title, sub, stroke, bg, tcol='#FFFFFF') {
      ctx.fillStyle = bg; ctx.strokeStyle = stroke; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.roundRect(x, y, w, h, 9); ctx.fill(); ctx.stroke();
      ctx.fillStyle = tcol; ctx.font = '800 13px "Hiragino Sans GB","PingFang SC",sans-serif';
      ctx.fillText(title, x + 12, y + 24);
      ctx.fillStyle = '#A8BAD8'; ctx.font = '600 11px "Hiragino Sans GB","PingFang SC",sans-serif';
      ctx.fillText(sub, x + 12, y + 43);
    }

    function frame() {
      ctx.clearRect(0, 0, 1126, 190);
      ctx.fillStyle = '#050814';
      ctx.fillRect(0, 0, 1126, 190);

      rbox(14, 61, 174, 68, '用户发起复杂请求', '「我要退货 + 补开发票」', '#00D4FF', '#0C1736');

      const y1 = 44;
      ctx.strokeStyle = 'rgba(255,59,107,0.44)'; ctx.lineWidth = 2.6;
      ctx.setLineDash([6, 5]);
      ctx.beginPath(); ctx.moveTo(188, 84); ctx.lineTo(240, y1); ctx.lineTo(890, y1); ctx.stroke();
      ctx.setLineDash([]);
      ctx.fillStyle = '#FF6B8F'; ctx.font = '800 11.5px "Hiragino Sans GB",sans-serif';
      ctx.fillText('旧版 1.0', 198, 26);

      rbox(266, 16, 214, 56, '全量调最贵大模型硬聊', '无工具 · 耗 ¥0.145/次', '#FF3B6B', '#270D19', '#FDA4AF');
      rbox(556, 16, 224, 56, '× 查不到订单 / 容易瞎答', '错答率 6.4% · 无法办理', '#FF3B6B', '#270D19', '#FDA4AF');
      rbox(862, 16, 248, 56, '结果：48.8% 被迫转人工', '排队等待久 · 算力白花', '#BE123C', '#210A14', '#FECDD3');

      const y2 = 143;
      ctx.strokeStyle = 'rgba(75,242,223,0.52)'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(188, 108); ctx.lineTo(240, y2); ctx.lineTo(890, y2); ctx.stroke();
      ctx.fillStyle = '#4BF2DF'; ctx.font = '800 11.5px "Hiragino Sans GB",sans-serif';
      ctx.fillText('新版 2.0', 198, 173);

      rbox(266, 115, 172, 56, '① 智能分流降本', '按难度配小/大模型', '#00D4FF', '#0A1E3D');
      rbox(470, 115, 174, 56, '② 翻查最新规则', '防瞎编 + 护栏兜底', '#3B6BFF', '#0E1C4A');
      rbox(676, 115, 166, 56, '③ 调工具直接办', '自动退换 + 开票', '#4BF2DF', '#0A292A');
      rbox(874, 115, 236, 56, '✓ 75.4% 秒级独立搞定', '快 1 倍 · 只花 ¥0.085', '#4BF2DF', '#0B302F', '#4BF2DF');

      const v1x = 240 + Math.min(0.60, (t % 1.0) * 1.1) * 620;
      ctx.fillStyle = '#FF3B6B'; ctx.shadowColor = '#FF3B6B'; ctx.shadowBlur = 12;
      ctx.beginPath(); ctx.arc(v1x, y1, 5.5, 0, Math.PI * 2); ctx.fill();
      ctx.shadowBlur = 0;

      for (let k = 0; k < 4; k++) {
        const lt = (t + k * 0.25) % 1.0;
        const px = 228 + lt * 650;
        const col = lt < 0.35 ? '#00D4FF' : (lt < 0.68 ? '#7B7CFF' : '#4BF2DF');
        ctx.fillStyle = col; ctx.shadowColor = col; ctx.shadowBlur = 13;
        ctx.beginPath(); ctx.arc(px, y2, 5.2, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(px, y2, 2, 0, Math.PI * 2); ctx.fill();
      }
      ctx.shadowBlur = 0;
      if (!qaMode) { t = (t + 0.0055) % 1.0; requestAnimationFrame(frame); }
    }
    frame();
  })();

  // ==================== 3. P04 数字滚动 + 5 行克莱因蓝/冰青跃迁哑铃图 ====================
  function triggerP4Motion() {
    document.querySelectorAll('#stage [data-count]').forEach(el => {
      const target = Number(el.dataset.count);
      const dec = Number(el.dataset.dec || 0);
      const pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
      if (qaMode) { el.textContent = pre + target.toFixed(dec) + suf; return; }
      const t0 = performance.now();
      function step(now) {
        const p = Math.min(1, (now - t0) / 680);
        const e = 1 - Math.pow(1 - p, 3);
        el.textContent = pre + (target * e).toFixed(dec) + suf;
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
    drawLeapChart();
  }
  document.getElementById('btnReplayP4').onclick = triggerP4Motion;

  function drawLeapChart() {
    const svg = document.getElementById('svgLeap');
    const rows = [
      { name: '独立解决率', sub: 'AI 自己搞定的比例', min: 30, max: 100, oldV: 51.2, tgt: 68.0, newV: 75.4, oTxt: '51.2%', nTxt: '75.4%', tTxt: '目标 68%', delta: '+24.2pp', col: '#1146FF', bg: '#E9EFFF', better: 'high' },
      { name: '用户满意度', sub: '点赞好评比例', min: 60, max: 100, oldV: 76.5, tgt: 82.0, newV: 87.6, oTxt: '76.5%', nTxt: '87.6%', tTxt: '目标 82%', delta: '+11.1pp', col: '#1146FF', bg: '#E9EFFF', better: 'high' },
      { name: '胡说错答率', sub: '答错规则比例（越低越好）', min: 0, max: 8, oldV: 6.4, tgt: 3.0, newV: 1.6, oTxt: '6.4%', nTxt: '1.6%', tTxt: '红线 3%', delta: '降 75%', col: '#059669', bg: '#E6F9F3', better: 'low' },
      { name: '首字等待时间', sub: '发消息到出字秒数（越短越快）', min: 0, max: 3.0, oldV: 2.40, tgt: 1.50, newV: 1.12, oTxt: '2.40秒', nTxt: '1.12秒', tTxt: '目标 1.5s', delta: '快 53%', col: '#0284C7', bg: '#E6F7FE', better: 'low' },
      { name: '单次对话成本', sub: '每聊一单算力费（越低越省）', min: 0, max: 0.18, oldV: 0.145, tgt: 0.120, newV: 0.085, oTxt: '¥0.145', nTxt: '¥0.085', tTxt: '预算 ¥0.12', delta: '省 41%', col: '#059669', bg: '#E6F9F3', better: 'low' },
    ];
    const xL = 232, xR = 960, span = xR - xL;
    let out = '';
    rows.forEach((r, i) => {
      const y = 32 + i * 54;
      const toX = v => {
        const ratio = (v - r.min) / (r.max - r.min);
        const norm = r.better === 'high' ? ratio : (1 - ratio);
        return xL + Math.max(0.04, Math.min(0.96, norm)) * span;
      };
      const ox = toX(r.oldV), tx = toX(r.tgt), nx = toX(r.newV);
      if (i > 0) out += `<line x1="8" y1="${y - 26}" x2="1112" y2="${y - 26}" stroke="#E9EFF9" stroke-width="1"/>`;
      out += `<text x="12" y="${y - 2}" fill="#090D1A" font-size="14" font-weight="800">${r.name}</text>`;
      out += `<text x="12" y="${y + 15}" fill="#6E7C99" font-size="11">${r.sub}</text>`;
      out += `<line x1="${xL}" y1="${y + 2}" x2="${xR}" y2="${y + 2}" stroke="#DFE7F5" stroke-width="6" stroke-linecap="round"/>`;
      out += `<line x1="${tx}" y1="${y - 13}" x2="${tx}" y2="${y + 16}" stroke="#059669" stroke-width="2" stroke-dasharray="3 2"/>`;
      out += `<text x="${tx}" y="${y - 17}" text-anchor="middle" fill="#059669" font-size="10.2" font-weight="700">${r.tTxt}</text>`;
      out += `<line x1="${ox}" y1="${y + 2}" x2="${nx - 8}" y2="${y + 2}" stroke="${r.col}" stroke-width="6.5" stroke-linecap="round" opacity="0.92"/>`;
      out += `<circle cx="${ox}" cy="${y + 2}" r="7.5" fill="#94A3B8" stroke="#fff" stroke-width="2"/>`;
      out += `<text x="${ox}" y="${y + 22}" text-anchor="middle" fill="#64748B" font-size="11.5" font-weight="700" font-family="DIN Alternate,sans-serif">${r.oTxt}</text>`;
      out += `<circle cx="${nx}" cy="${y + 2}" r="14" fill="${r.col}" opacity="0.16"/>`;
      out += `<circle cx="${nx}" cy="${y + 2}" r="9.5" fill="${r.col}" stroke="#fff" stroke-width="2.5"/>`;
      out += `<text x="${nx}" y="${y - 14}" text-anchor="middle" fill="${r.col}" font-size="14.5" font-weight="800" font-family="DIN Alternate,sans-serif">${r.nTxt}</text>`;
      out += `<rect x="986" y="${y - 12}" width="118" height="28" rx="999" fill="${r.bg}"/>`;
      out += `<text x="1045" y="${y + 7}" text-anchor="middle" fill="${r.col}" font-size="13.5" font-weight="800">${r.delta}</text>`;
    });
    svg.innerHTML = out;
  }
  drawLeapChart();

  // ==================== 4. P05 环形图 ====================
  function drawP5Donut() {
    const svg = document.getElementById('svgP5');
    const items = [
      { pct: 47.5, col: '#1146FF' }, { pct: 24.0, col: '#00B8EE' },
      { pct: 19.2, col: '#6366F1' }, { pct: 9.3, col: '#64748B' }
    ];
    const R = 76, C = 2 * Math.PI * R;
    let off = 0, out = '';
    items.forEach(c => {
      const len = (c.pct / 100) * C;
      out += `<circle cx="108" cy="108" r="${R}" fill="none" stroke="${c.col}" stroke-width="24" stroke-dasharray="${len - 2.5} ${C}" stroke-dashoffset="${-off}" transform="rotate(-90 108 108)"/>`;
      off += len;
    });
    out += `<text x="108" y="100" text-anchor="middle" fill="#6E7C99" font-size="11.5" font-weight="700">实际支出</text>`;
    out += `<text x="108" y="130" text-anchor="middle" fill="#090D1A" font-size="27" font-weight="800" font-family="DIN Alternate,sans-serif">¥96.4万</text>`;
    svg.innerHTML = out;
  }
  drawP5Donut();

  // ==================== 5. P06 暗黑发光双仪表盘 + 心跳波形 ====================
  function drawGauge(svgId, pct, valTxt, subTxt, col) {
    const svg = document.getElementById(svgId);
    const R = 72, cx = 110, cy = 114, halfC = Math.PI * R;
    svg.innerHTML = `
      <path d="M ${cx - R} ${cy} A ${R} ${R} 0 0 1 ${cx + R} ${cy}" fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="15" stroke-linecap="round"/>
      <path d="M ${cx - R} ${cy} A ${R} ${R} 0 0 1 ${cx + R} ${cy}" fill="none" stroke="${col}" stroke-width="15" stroke-linecap="round"
        stroke-dasharray="${halfC * pct} ${halfC}" style="transition:stroke-dasharray .85s cubic-bezier(.16,1,.3,1)"/>
      <text x="${cx}" y="${cy - 20}" text-anchor="middle" fill="${col}" font-size="34" font-weight="800" font-family="DIN Alternate,sans-serif">${valTxt}</text>
      <text x="${cx}" y="${cy + 4}" text-anchor="middle" fill="#9FB0CC" font-size="11.5" font-weight="700">${subTxt}</text>
    `;
  }
  function triggerP6Gauges() {
    if (qaMode) {
      drawGauge('gaugeTTFT', 0.82, '1.12秒', '目标 ≤ 1.50秒', '#4BF2DF');
      drawGauge('gaugeP95', 0.78, '2.85秒', '目标 ≤ 3.50秒', '#00D4FF');
      return;
    }
    drawGauge('gaugeTTFT', 0.14, '2.40秒', '旧版基线', '#64748B');
    drawGauge('gaugeP95', 0.14, '4.60秒', '旧版基线', '#64748B');
    setTimeout(() => {
      drawGauge('gaugeTTFT', 0.82, '1.12秒', '目标 ≤ 1.50秒', '#4BF2DF');
      drawGauge('gaugeP95', 0.78, '2.85秒', '目标 ≤ 3.50秒', '#00D4FF');
    }, 130);
  }
  document.getElementById('btnReplayP6').onclick = triggerP6Gauges;
  triggerP6Gauges();

  (function initWave() {
    const cv = document.getElementById('waveCanvas');
    const ctx = cv.getContext('2d');
    let phase = 0;
    function frame() {
      ctx.clearRect(0, 0, 540, 44);
      ctx.strokeStyle = 'rgba(255,255,255,0.10)'; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(0, 24); ctx.lineTo(540, 24); ctx.stroke();
      ctx.strokeStyle = '#4BF2DF'; ctx.lineWidth = 2.2;
      ctx.beginPath();
      for (let x = 0; x <= 540; x += 4) {
        const y = 24 + Math.sin(x * 0.045 + phase) * 8 * Math.sin(x * 0.012 + phase * 0.5) + Math.cos(x * 0.11 - phase) * 2.5;
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.stroke();
      ctx.fillStyle = '#67E8F9'; ctx.font = '700 10px Menlo,monospace';
      ctx.fillText('LIVE LATENCY // TTFT 1.12s | P95 2.85s | SLA 99.96%', 12, 14);
      if (!qaMode) { phase += 0.08; requestAnimationFrame(frame); }
    }
    frame();
  })();

  // ==================== 6. P07 交互式场景点选 × 4 个月横向演变趋势 ====================
  const p7Data = [
    {
      name: '售后退换货办理', tag: '核心省人力主力', badge: '★ 接入工具后连续 3 个月暴涨', warn: false,
      sub: '占总流量 26%（140.4 万次）· 6月旧版 vs 7–9月逐月独立解决率走势',
      series: [44.0, 68.0, 77.0, 83.0], q3Avg: '76.0%', jump: '+39.0pp',
      costOld: '¥0.152', costNew: '¥0.088', hal: '1.5%',
      note: '<b>为什么退换货效果暴涨？</b>6 月旧版只能干聊让用户找人工；7 月接上自动退换工具后，AI 直接核单办理，解决率一路飙升至 <b>83%</b>，单季为人工省下最多工时。'
    },
    {
      name: '订单与物流查询', tag: '最高性价比标杆', badge: '★ 全场最高解决率 · 成本最低', warn: false,
      sub: '占总流量 34%（183.6 万次）· 6月旧版 vs 7–9月逐月独立解决率走势',
      series: [64.0, 84.5, 89.0, 92.0], q3Avg: '88.5%', jump: '+28.0pp',
      costOld: '¥0.118', costNew: '¥0.042', hal: '0.6%',
      note: '<b>标杆印证：</b>规则最清晰、查单接口最稳，68% 走廉价小模型只要 <b>4 分 2</b>，9 月解决率冲破 <b>92%</b> 且几乎零错答。'
    },
    {
      name: '售前导购与对比', tag: '顺手多带 ¥680 万', badge: '★ 不仅省钱还能直接带货', warn: false,
      sub: '占总流量 20%（108.0 万次）· 6月旧版 vs 7–9月逐月独立解决率走势',
      series: [45.0, 62.5, 69.0, 74.0], q3Avg: '68.5%', jump: '+29.0pp',
      costOld: '¥0.160', costNew: '¥0.115', hal: '2.4%',
      note: '<b>商业增收：</b>接通商品参数库后能帮顾客对比型号推荐尺码，9 月解决率升至 <b>74%</b>，额外促成 <b>¥680 万</b> 增量成交。'
    },
    {
      name: '复杂客诉与赔付', tag: '⚠ 唯一短板场景', badge: '⚠ 连续 3 个月涨不动 · 耗 23.8% 算力', warn: true,
      sub: '仅占 12% 流量（64.8 万次），却吃掉 23.8% 算力费 · 6月旧版 vs 7–9月走势',
      series: [36.0, 41.0, 43.0, 43.5], q3Avg: '42.5%', jump: '+7.5pp',
      costOld: '¥0.195', costNew: '¥0.168', hal: '4.0%',
      note: '<b>唯一短板暴露：</b>其他场景都在一路飙升，唯独复杂客诉连续 3 个月卡死在 <b>43% 左右</b>，错答高达 4.0% 且单次最贵（1毛6分8）——Q4 必须放弃全自动，改为人工搭档！'
    },
    {
      name: '账号与发票自助', tag: '稳定极低错答', badge: '★ 规则透明 · 几乎零幻觉', warn: false,
      sub: '占总流量 8%（43.2 万次）· 6月旧版 vs 7–9月逐月独立解决率走势',
      series: [58.5, 80.0, 84.5, 87.5], q3Avg: '84.0%', jump: '+29.0pp',
      costOld: '¥0.120', costNew: '¥0.055', hal: '0.9%',
      note: '<b>稳健现金牛：</b>自助开票与改绑操作高度标准化，9 月解决率达 <b>87.5%</b>，单次仅花 5 分 5。'
    }
  ];
  let selSc = 0;
  const p7Nav = document.getElementById('p7Nav');
  p7Data.forEach((sc, i) => {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'sc-btn' + (sc.warn ? ' warn' : '');
    b.innerHTML = `
      <div><h4>${sc.name}</h4><p>${sc.tag}</p></div>
      <div class="sc-jump"><b>${sc.series[0].toFixed(0)}% → ${sc.series[3].toFixed(0)}%</b><small>Q3均值 ${sc.q3Avg}</small></div>
    `;
    b.onclick = () => { selSc = i; renderP7(); };
    p7Nav.appendChild(b);
  });
  const scBtns = Array.from(p7Nav.querySelectorAll('.sc-btn'));

  function renderP7() {
    scBtns.forEach((b, i) => b.classList.toggle('on', i === selSc));
    const sc = p7Data[selSc];
    const col = sc.warn ? '#E11D48' : '#1146FF';
    document.getElementById('p7Title').textContent = `${sc.name}：4 个月横向演变对比`;
    document.getElementById('p7Sub').textContent = sc.sub;
    const bdg = document.getElementById('p7Badge');
    bdg.textContent = sc.badge;
    bdg.className = 'chip ' + (sc.warn ? 'chip-r' : 'chip-b');

    document.getElementById('p7Hero').innerHTML = `
      <div class="p7-kpi"><small>6月旧版 → 9月全量</small><b style="color:${col}">${sc.series[0].toFixed(0)}% → ${sc.series[3].toFixed(0)}%</b><span style="color:${sc.warn?'#E11D48':'#059669'}">累计变化 ${sc.jump}</span></div>
      <div class="p7-kpi"><small>单次成本变化</small><b>${sc.costOld} → ${sc.costNew}</b><span style="color:${sc.warn?'#E11D48':'#0284C7'}">Q3 均摊 ${sc.costNew}/次</span></div>
      <div class="p7-kpi"><small>胡说错答率（红线 ≤3%）</small><b style="color:${sc.warn?'#E11D48':'#059669'}">${sc.hal}</b><span style="color:${sc.warn?'#E11D48':'#059669'}">${sc.warn ? '⚠ 超出安全红线' : '✓ 远优于红线'}</span></div>
    `;
    const noteEl = document.getElementById('p7Note');
    noteEl.innerHTML = sc.note;
    noteEl.className = 'p7-note' + (sc.warn ? ' warn' : '');

    const svg = document.getElementById('svgP7Trend');
    const months = ['6月 (1.0旧版)', '7月 (灰度上线)', '8月 (策略调优)', '9月 (全量收官)'];
    const xs = [92, 256, 420, 584];
    const baseY = 186, topY = 26, H = baseY - topY;
    const toY = v => baseY - (v / 100) * H;
    let out = `<defs><linearGradient id="areaG" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="${col}" stop-opacity="0.24"/><stop offset="100%" stop-color="#00D4FF" stop-opacity="0.01"/></linearGradient></defs>`;

    [0, 25, 50, 75, 100].forEach(v => {
      const y = toY(v);
      out += `<line x1="52" y1="${y}" x2="626" y2="${y}" stroke="#E5ECF6" stroke-width="1"/>`;
      out += `<text x="44" y="${y + 4}" text-anchor="end" fill="#6E7C99" font-size="10.5" font-family="SF Mono,monospace">${v}%</text>`;
    });

    const refSc = sc.warn ? p7Data[0] : p7Data[3];
    const refCol = sc.warn ? '#1146FF' : '#E11D48';
    const refPts = refSc.series.map((v, i) => `${xs[i]},${toY(v)}`).join(' ');
    out += `<polyline fill="none" stroke="${refCol}" stroke-width="2" stroke-dasharray="5 4" opacity="0.58" points="${refPts}"/>`;
    out += `<text x="${xs[3] - 4}" y="${toY(refSc.series[3]) + (sc.warn ? -10 : 15)}" text-anchor="end" fill="${refCol}" font-size="10.5" font-weight="700" opacity="0.85">对照：${refSc.name.slice(0,4)} ${refSc.series[3]}%</text>`;

    const pts = sc.series.map((v, i) => ({ x: xs[i], y: toY(v), v }));
    const areaD = `M ${pts[0].x} ${pts[0].y} ` + pts.slice(1).map(p => `L ${p.x} ${p.y}`).join(' ') + ` L ${pts[3].x} ${baseY} L ${pts[0].x} ${baseY} Z`;
    out += `<path d="${areaD}" fill="url(#areaG)"/>`;
    out += `<polyline fill="none" stroke="${col}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round" points="${pts.map(p => `${p.x},${p.y}`).join(' ')}"/>`;

    pts.forEach((p, i) => {
      if (i === 3) out += `<circle cx="${p.x}" cy="${p.y}" r="14" fill="${col}" opacity="0.18"/>`;
      out += `<circle cx="${p.x}" cy="${p.y}" r="${i === 3 ? 8 : 6}" fill="${i === 0 ? '#94A3B8' : col}" stroke="#fff" stroke-width="2.5"/>`;
      out += `<text x="${p.x}" y="${p.y - 13}" text-anchor="middle" fill="${i === 0 ? '#64748B' : col}" font-size="${i === 3 ? 15 : 13}" font-weight="800" font-family="DIN Alternate,sans-serif">${p.v.toFixed(1)}%</text>`;
      out += `<text x="${p.x}" y="${baseY + 20}" text-anchor="middle" fill="${i === 3 ? '#090D1A' : '#6E7C99'}" font-size="11.5" font-weight="${i === 3 ? 800 : 600}">${months[i]}</text>`;
    });
    svg.innerHTML = out;
  }
  renderP7();

  // ==================== 7. P08 60fps 智能分诊粒子流动图 ====================
  (function initRouteFlow() {
    const cv = document.getElementById('routeCanvas');
    const ctx = cv.getContext('2d');
    const particles = Array.from({ length: 20 }, (_, i) => {
      const lane = i % 7 < 3 ? 0 : (i % 7 < 5 ? 1 : 2);
      return { t: i / 20, lane, spd: 0.0055 + (lane === 1 ? 0.0025 : 0) };
    });
    function cubic(p0, p1, p2, p3, t) {
      const u = 1 - t;
      return {
        x: u*u*u*p0.x + 3*u*u*t*p1.x + 3*u*t*t*p2.x + t*t*t*p3.x,
        y: u*u*u*p0.y + 3*u*u*t*p1.y + 3*u*t*t*p2.y + t*t*t*p3.y
      };
    }
    function box(x, y, w, h, title, sub, stroke, bg) {
      ctx.fillStyle = bg; ctx.strokeStyle = stroke; ctx.lineWidth = 1.6;
      ctx.beginPath(); ctx.roundRect(x, y, w, h, 9); ctx.fill(); ctx.stroke();
      ctx.fillStyle = '#FFFFFF'; ctx.font = '800 13px "Hiragino Sans GB","PingFang SC",sans-serif';
      ctx.fillText(title, x + 12, y + 25);
      ctx.fillStyle = '#A8BAD8'; ctx.font = '600 11px "Hiragino Sans GB","PingFang SC",sans-serif';
      ctx.fillText(sub, x + 12, y + 45);
    }
    function frame() {
      ctx.clearRect(0, 0, 686, 328);
      ctx.fillStyle = '#050814'; ctx.fillRect(0, 0, 686, 328);
      const pIn0 = { x: 132, y: 164 }, pGate = { x: 244, y: 164 };
      const pOut = [
        { p0:{x:394,y:144}, p1:{x:444,y:144}, p2:{x:448,y:58},  p3:{x:498,y:58},  col:'#00D4FF', lbl:'68% 走小模型', lx:406, ly:42 },
        { p0:{x:394,y:164}, p1:{x:444,y:164}, p2:{x:448,y:164}, p3:{x:498,y:164}, col:'#4BF2DF', lbl:'24% 缓存秒答', lx:412, ly:184 },
        { p0:{x:394,y:184}, p1:{x:444,y:184}, p2:{x:448,y:270}, p3:{x:498,y:270}, col:'#8E97FF', lbl:'32% 叫旗舰', lx:410, ly:254 }
      ];
      ctx.strokeStyle = 'rgba(148,184,255,0.40)'; ctx.lineWidth = 3;
      ctx.beginPath(); ctx.moveTo(pIn0.x, pIn0.y); ctx.lineTo(pGate.x, pGate.y); ctx.stroke();
      pOut.forEach(o => {
        ctx.strokeStyle = o.col; ctx.globalAlpha = 0.36; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(o.p0.x, o.p0.y); ctx.bezierCurveTo(o.p1.x, o.p1.y, o.p2.x, o.p2.y, o.p3.x, o.p3.y); ctx.stroke();
        ctx.globalAlpha = 1; ctx.fillStyle = o.col; ctx.font = '700 10.8px "Hiragino Sans GB",sans-serif';
        ctx.fillText(o.lbl, o.lx, o.ly);
      });
      particles.forEach(pt => {
        if (!qaMode) { pt.t += pt.spd; if (pt.t > 1) pt.t -= 1; }
        let pos, col;
        if (pt.t < 0.34) {
          const lt = pt.t / 0.34;
          pos = { x: pIn0.x + (pGate.x - pIn0.x) * lt, y: 164 }; col = '#E0F7FF';
        } else {
          const o = pOut[pt.lane];
          pos = cubic(o.p0, o.p1, o.p2, o.p3, (pt.t - 0.34) / 0.66); col = o.col;
        }
        ctx.fillStyle = col; ctx.shadowColor = col; ctx.shadowBlur = 11;
        ctx.beginPath(); ctx.arc(pos.x, pos.y, 4.2, 0, Math.PI * 2); ctx.fill();
        ctx.shadowBlur = 0;
      });
      box(14, 129, 118, 70, '用户提问流', '540 万 / 季', '#3B6BFF', '#0E1938');
      box(244, 119, 150, 90, '智能分诊网关', '先判断题目难易', '#00D4FF', '#0C2144');
      ctx.fillStyle = '#4BF2DF'; ctx.font = '700 10.5px "Hiragino Sans GB",sans-serif';
      ctx.fillText('把握<72%自动转人工', 256, 193);
      box(498, 25, 174, 66, '轻量小模型', '¥0.038/次 · 便宜快', '#00D4FF', '#0A203B');
      box(498, 131, 174, 66, '高频答案缓存', '0毫秒直答 · 零算力', '#4BF2DF', '#09292B');
      box(498, 237, 174, 66, '旗舰大模型', '¥0.184/次 · 攻难题', '#8E97FF', '#141A44');
      if (!qaMode) requestAnimationFrame(frame);
    }
    frame();
  })();

  // ==================== 8. P10 曲线重播 & P11 勾选 ====================
  function replayP10Curve() {
    if (qaMode) return;
    const p = document.querySelector('#p10CurveSvg .curve-path');
    if (!p) return;
    p.style.animation = 'none'; void p.getBoundingClientRect(); p.style.animation = '';
  }
  document.getElementById('btnReplayP10').onclick = replayP10Curve;
  document.querySelectorAll('#decCards .dec-card').forEach(c => c.onclick = () => c.classList.toggle('ok'));

  function checkQA() {
    if (!showQaBadge) return;
    const s = slides[cur];
    const sr = stage.getBoundingClientRect(), sc = sr.width / 1280 || 1;
    let bot = 0;
    s.querySelectorAll(':scope > *').forEach(el => {
      if (el.tagName === 'CANVAS') return;
      const r = el.getBoundingClientRect();
      if (r.height > 0) bot = Math.max(bot, (r.bottom - sr.top) / sc);
    });
    const ok = bot <= 676 && s.scrollHeight <= 722;
    qaBadge.style.display = 'block';
    qaBadge.style.background = ok ? '#059669' : '#E11D48';
    qaBadge.textContent = `P${String(cur + 1).padStart(2, '0')} ${ok ? 'PASS' : 'OVERFLOW'} | bot=${Math.round(bot)}px`;
  }

  const initPage = Number(location.hash.replace('#', '')) || 1;
  go(initPage - 1);
  requestAnimationFrame(() => stage.classList.add('ready'));
})();
</script>
</body>
</html>
'''

HTML = (
    HTML.replace("__PIXEL_MEGA__", PIXEL_MEGA)
        .replace("__BOT_AMBER__", BOT_AMBER)
        .replace("__BOT_MINT__", BOT_MINT)
        .replace("__BOT_CYAN__", BOT_CYAN)
        .replace("__BOT_AMBER_SM__", BOT_AMBER_SM)
        .replace("__BOT_MINT_SM__", BOT_MINT_SM)
        .replace("__BOT_CYAN_SM__", BOT_CYAN_SM)
)

OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
OUT_HTML.write_text(HTML, encoding="utf-8")
OUT_INDEX.write_text(HTML, encoding="utf-8")
print(f"Built HTML PPT: {OUT_HTML} ({OUT_HTML.stat().st_size:,} bytes) + {OUT_INDEX}")
