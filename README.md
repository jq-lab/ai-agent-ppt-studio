# AI Agent PPT Studio · 硬核科技动态汇报生成引擎

> **用纯 Python 代码一键生成「离线 60fps 动态 HTML 演示稿」+「内嵌 10 枚真实循环数据动图 (.gif) 的原生可编辑 `.pptx`」**  
> 零 `python-pptx` 依赖 · 零前端构建链 · 100% 原生 OOXML 矢量可编辑 · 融合 **Blue Halo 蓝光光晕 × Apple Mesh 液态渐变 × TapNow 像素科技风 × PPTPro 排版技法**

[![Live HTML Demo](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages%20在线全屏体验-1146FF?style=for-the-badge)](https://jq-lab.github.io/ai-agent-ppt-studio/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-4BF2DF?style=for-the-badge&logo=python&logoColor=060810)](scripts/build_all.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-00D4FF?style=for-the-badge)](LICENSE)

<p align="center">
  <img src="assets/slides/slide_01.jpg" alt="封面预览：灵犀 AI Agent 2.0 Q3 升级效能复盘" width="100%" />
</p>

---

## ✨ 在线体验与成品下载

- 🌐 **60fps 交互动态 HTML 在线演示**：👉 [点击打开全屏演示（GitHub Pages）](https://jq-lab.github.io/ai-agent-ppt-studio/)  
  *(快捷键：`← / →` 翻页 · `E` 原地改字 · `F` 全屏 · `R` 纯净录屏模式；P07 支持点击左侧五大场景切换 4 个月横向趋势，P11 支持现场勾选拍板卡)*
- 📊 **原生可编辑 PowerPoint 成品**：[dist/02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技版.pptx](dist/02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技版.pptx)  
  *(PowerPoint / Keynote / WPS 全兼容，全部文案、大数字、色块与光晕卡片均为原生可编辑对象，放映时内嵌 10 枚 2x 超采样循环数据动图自动播放)*

---

## 🎬 内嵌动态数据动图（Data Motion Graphics）一览

全部动图由 `scripts/build_pptx.py` 使用 Python `Pillow` 2x 超采样逐帧渲染并直接打包进 `.pptx`，静态预览（第 0 帧）清晰锐利，演示放映无缝循环：

| P03 · V1.0 卡壳 vs V2.0 三大突破实时对照 | P08 · 68%/24%/32% 智能分诊粒子流动图 |
| :---: | :---: |
| ![V1 vs V2 流水线动图](assets/gifs/anim_v1v2_sim.gif) | ![智能路由粒子流动图](assets/gifs/anim_routing_flow.gif) |

**P10 · 融合小红书 PPTPro 置顶《在计划》发光彗星指数爬坡曲线**
<p align="center">
  <img src="assets/gifs/anim_pptpro_curve.gif" alt="PPTPro 发光指数爬坡曲线动图" width="96%" />
</p>

---

## 🎨 核心视觉与信息设计方法论

本引擎沉淀了 5 条高管汇报级 PPT 生成规范：

1. **三合一视觉基因融合**
   - **Blue Halo 蓝光光晕**：冷雾白画布 (`#EEF2F8`) + 极黑蓝核卡片向外辐射高饱和克莱因蓝→冰青光晕 (`#1146FF → #00D4FF`)，`.pptx` 使用原生 DrawingML `<a:outerShdw>` + `<a:glow>` 还原。
   - **Apple Mesh 液态渐变**：午夜靛黑天际 + 底部冰青/电光蓝/薰衣草紫 (`#00D4FF` / `#1146FF` / `#8E97FF`) 弥散光底 + 磨砂玻璃胶囊。
   - **TapNow 像素科技潮牌风**：极黑圆点半调网点底纹 + 4 枚自研 8-bit 像素精灵（暖黄/薄荷青/天空蓝智能体 + 像素小喇叭）+ 薄荷青 (`#4BF2DF`) 高亮 + 巨号纯白数字与细竖线分割 (`75.4% | 1.6% | 8分5 | 1 : 4.44`)。
2. **「说人话」零门槛指标翻译**：每个专业指标下方必配 1 句白话业务含义（如「独立解决率 75.4% = 每 4 个顾客 3 个由 AI 直接搞定」「单次成本 ¥0.085 = 8 分 5 厘，比人工便宜 36 倍」），不懂 AI 类目也能 2 秒读懂。
3. **严格 ≤ 2 大主视觉模块 + 30% 呼吸留白**：每页只保留「左/右」或「上/下」两大主视觉模块，彻底删除口述即可讲清的抽检/口径细则。
4. **全套 11 页零重复图表形式**：流水线对照动画 (P03) → 横向跃迁哑铃滑轨 (P04) → 环形图+真实长度 4.44× 杠杆条 (P05) → 暗黑双仪表盘+比例分流条 (P06) → 场景交互 4 个月横向面积折线 (P07) → 智能路由粒子流 (P08) → 错因面积占比块 Treemap (P09) → PPTPro 4 栏指数爬坡曲线 (P10)。
5. **16:9 绝对锁定视口**：HTML 采用绝对居中 `translate(-50%,-50%) scale(...)` 严控 `1280×720`，在任何窄屏/分屏/高分屏下永不变形遮挡。

---

## 🖼️ 全 11 页成品画廊

| P02 · 目录（Blue Halo 对角黑核卡） | P03 · V1 vs V2 三大突破 |
| :---: | :---: |
| ![](assets/slides/slide_02.jpg) | ![](assets/slides/slide_03.jpg) |
| **P04 · 核心成果（横向跃迁哑铃滑轨）** | **P05 · 财务账本（1:4.44 长度杠杆）** |
| ![](assets/slides/slide_04.jpg) | ![](assets/slides/slide_05.jpg) |
| **P06 · 速度仪表盘与 540 万分流** | **P07 · 场景 4 个月横向对比（默认退换货）** |
| ![](assets/slides/slide_06.jpg) | ![](assets/slides/slide_07.jpg) |
| **P08 · 智能分诊省钱引擎（粒子流动图）** | **P09 · 核心洞察（Treemap 亮明谜题）** |
| ![](assets/slides/slide_08.jpg) | ![](assets/slides/slide_09.jpg) |
| **P10 · Q4 降本增效规划（PPTPro 曲线）** | **P11 · 暗黑像素天团终章拍板** |
| ![](assets/slides/slide_10.jpg) | ![](assets/slides/slide_11.jpg) |

---

## 🚀 一键复现与二次开发

仅需 Python 3.10+ 与 `Pillow`，无需安装 `python-pptx` 或 Node.js：

```bash
git clone https://github.com/jq-lab/ai-agent-ppt-studio.git
cd ai-agent-ppt-studio
pip install -r requirements.txt

# 极速构建（生成离线 HTML + index.html + 4 枚像素精灵 + 10 枚循环 GIF + 原生可编辑 .pptx）
python3 scripts/build_all.py

# 如修改了图表/配色，需用本地 Headless Chrome 重抓 2x Retina 截图后再打包：
python3 scripts/build_all.py --with-chrome
```

---

## 📁 仓库目录结构

```text
ai-agent-ppt-studio/
├── index.html                      # GitHub Pages 根入口（60fps 动态 HTML PPT）
├── scripts/
│   ├── build_all.py                # 一键端到端构建流水线（支持 --with-chrome）
│   ├── build_html.py               # 单文件零依赖 60fps 动态 HTML 生成器
│   └── build_pptx.py               # 纯 Python OOXML 原生可编辑 .pptx + 像素精灵 + 10 枚 GIF 渲染器
├── data/
│   └── metrics_summary.json        # 演示项目核心指标与数学闭环数据源
├── dist/
│   ├── 02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技动态PPT.html
│   └── 02_项目汇报_灵犀AIAgent2.0_Q3效能复盘_硬核科技版.pptx
├── assets/
│   ├── slides/                     # 全 11 页 1600×900 成品预览图
│   ├── gifs/                       # 动态数据动图展示素材
│   ├── backgrounds/                # 2x Retina Mesh 暗黑底图 & Blue Halo 亮色底图
│   └── charts/                     # 2x Retina 高清静态图表裁剪素材
├── requirements.txt
└── LICENSE
```
