# 全书 SVG 插图改造与验证报告

- 项目：`kongbowoo/cybersec-agent`
- 分支：`docs/v2.3-complete-50`
- 范围：第 1～50 章。
- 资源：`book/assets/figures/`。
- 规范：`book/assets/DESIGN-GUIDE.md`。
- 验证器：`book/scripts/validate_figures.py`。
- CI：`.github/workflows/svg-figure-validation.yml`。

## 1. 改造覆盖

- 第 1～35 章：将章节内原 Mermaid 图解整理为每章 SVG 图解集。
- 第 36～45 章：保留原有主 SVG，并为剩余图解补充独立 SVG。
- 第 46～50 章：章节 SVG 图解集；第 46 章保留独立 API 时序图。
- 当前资源树统计：50 个章节 Markdown 文件，61 个 SVG 文件。

## 2. 自动化质量门禁

`validate_figures.py` 检查：
1. SVG 文件必须是可解析 XML，根节点属于 SVG 命名空间。
2. 必须有 `viewBox` 与可访问的 `title`。
3. 禁止 script、foreignObject、iframe、image 等元素。
4. 禁止外部 href/src 与外部 CSS URL。
5. 使用 CairoSVG 将每个 SVG 渲染为 PNG，验证输出文件存在且大小合理。
6. 检查每章 Markdown 至少引用一个 SVG。
7. 检查 SVG 相对引用路径真实存在且位于 figures 目录内。
8. 检查章节不再残留 Mermaid fenced code block。

## 3. 实际渲染

CI 工作流会上传 `svg-render-previews` Artifact，包含逐幅 PNG 预览。自动化渲染用于验证 XML 与渲染兼容性；不等于人工逐图审查图形布局、文字碰撞、箭头方向、技术语义或所有终端字体表现。

## 4. 已知限制与人工复核

- 部分早期章节 SVG 图解集由 Mermaid 节点/连线结构转换为通用矢量排版，仍需逐图核对复杂分支、状态迁移和时序语义。
- SVG 使用字体族回退声明，最终中文字体外观取决于阅读器和运行环境。
- CairoSVG 的 PNG 渲染通过不能证明所有浏览器、GitHub 预览、Office 或印刷排版完全一致。
- 不将自动化通过描述为出版级人工验收完成。

## 5. CI 状态

初始 61 幅 SVG 的 XML 解析与 PNG 渲染运行已成功，产出预览 Artifact。新增章节引用检查后，等待最新 CI 运行完成并在此更新最终状态。
