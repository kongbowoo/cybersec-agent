# 全书 SVG 独立性、XML 与实际渲染验收报告

- 日期：2026-12-15
- 分支：`docs/v2.3-complete-50`
- 工作流：[SVG Figure XML and Render Validation](https://github.com/kongbowoo/cybersec-agent/actions/runs/49486935247)
- 运行结论：成功（GitHub Actions）
- Python：3.11
- SVG 渲染器：CairoSVG
- CJK 字体：Noto Sans CJK SC

## 验收统计

| 项目 | 结果 |
|---|---:|
| Markdown 章节 | 50 |
| Markdown SVG 引用 | 145 |
| 独立 SVG 源文件 | 144 |
| 拆分出的独立图文件 | 32 |
| XML 与结构检查通过 | 144 |
| CairoSVG 实际光栅化成功 | 144 |
| 自动检查错误 | 0 |
| PNG 渲染预览 | 144 |

GitHub Actions 日志：

```text
Chapters: 50 | SVG refs: 145 | SVG files: 144 | rendered: 144 | errors: 0
XML validation, Markdown reference checks and CairoSVG raster rendering passed.
```

## 本次修改

1. 将原先纵向拼接多个流程图的 overview SVG 拆成独立文件；每个文件有自己的 `viewBox`、背景、defs、标题元数据和描述元数据。
2. 清理 SVG 画布中可见的章节标题、图号、图解序号、页眉/页脚式文字；无障碍用途的 `<title>`/`<desc>` 作为元数据保留，不绘制到画布。
3. 删除装饰性数字徽标；协议字段、阈值、端口和有技术语义的数据值不按装饰编号处理。
4. 将章节图注放回 Markdown，图像文件本身保持可独立引用。
5. 重绘第 1 章反馈闭环、决策范式、实验决策流程；重绘第 2 章 Agent 工具调用与聊天机器人差异；优化第 3 章感知行动闭环、第 31 章多智能体证据协同、第 36 章 Harness 控制链、第 37 章故障恢复、第 41 章信任边界、第 42 章 PCAP 解析、第 43 章 DNS RSL、第 44 章 DDoS 防护、第 45 章威胁情报、第 46～47 章服务交互和第 50 章性能验收图。
6. 添加统一的 SVG 设计规范和自动化拆图/清理脚本。

## 检查内容

- XML 可解析，SVG 根元素和 `viewBox` 有效。
- SVG ID 唯一，无脚本、foreignObject、iframe、外部图片和外部资源引用。
- 50 章 Markdown 的 SVG 引用路径有效。
- 144 个 SVG 全部由 CairoSVG 输出有效 PNG。
- 生成 HTML 图库索引，便于浏览和人工视觉审阅。

## 渲染预览

GitHub Actions Artifact：[`svg-render-previews`](https://github.com/kongbowoo/cybersec-agent/actions/runs/49486935247/artifacts/16854226334)

包含 144 个 PNG、HTML 图库索引和 JSON 校验报告。

## 验收边界

本次已完成全书 SVG 的独立化处理、可见标题/图号清理、XML 检查和实际光栅化；第 1～7 章、第 31 章、第 36～45 章及第 46、47、50 章的重点流程图进行了针对性重绘或布局修正；修复了多层嵌套 transform 导致的早期章节空白图、CJK 字体回退和旧清理脚本误删首节点标签问题。人工视觉抽查覆盖 Agent 工具调用、多智能体协作、Harness、信任边界、PCAP、DNS RSL、DDoS、威胁情报、性能验收、Python 对象模型和 Agent 工具调用控制链等图。自动渲染通过不等于 144 幅图均已完成人工出版级视觉和技术语义终审。此次对重点图进行了结构性重绘，对 1～50 章 detail 图中的装饰性阶段编号进行了清理；仍需逐图复核剩余 overview 图的连线拓扑、语义和版面。已对 144 幅 SVG 全部完成 XML 检查、标签/形状存在性检查和 PNG 光栅化；并制作 6 组缩略图进行分批视觉审阅。仍建议对复杂箭头拓扑、文字密度和正文语义进行出版前逐图终审。不能将自动化校验结果表述为全书每张图均已人工审美验收。
