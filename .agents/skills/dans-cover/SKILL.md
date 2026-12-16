---
name: dans-cover
description: 为 Dan 的博客文章设计、生成或精修无字封面。读稿提炼视觉隐喻，用 ImageGen 和固定参考图制作暖象牙纸、深海蓝与琥珀橙的现代主义纸雕拼贴。适用于“给这篇文章画封面”“生成博客头图”“封面提示词”“精修这张封面”。
---

# Dan 的博客封面 · Analog Intelligence

**远看是一个符号，近看是一个系统。** 用复古科学杂志的印刷语言讲今天的故事。默认一张 4:3 横向、无字、不透明的 PNG。以用户最近指定的主题、数量和比例为准。

## 先读文章，再选画面

1. 读取指定稿件，包括开头与结尾。若只有选题，基于已知内容设计；有多篇稿件且无法辨认目标时才询问。区分标题吸引读者的问题、作者最终的判断、写作中的情绪转折。
2. 从原文找一个能画出来的关系，用一句话描述两个事物之间的动作、距离或力量差异。优先采用作者自己的比喻，别把每一节变成图标。例：文章说两种智能共同探索，就画小船和巨鲸各自前行，不画人骑鲸，也不画几百个窗口。
3. 用户只问建议时，给 2–3 种真正不同的隐喻及构图，推荐一个，不消耗出图额度。只要提示词时输出可复制的提示词和参考图角色。明确要求绘制时直接生成；已选方向不再询问、也不顺带画其他方案。要求“几张”且未指定数量时默认两个方向各一张。

## 固定画风，变化叙事

相对路径从本 Skill 目录解析，调用工具前转换成绝对路径。先看 `assets/style.jpg`，作为长期风格基准。它只约束纸感、印色、层次和线条密度，不带入人像。若有指定构图稿或待精修图，将其作为图 1，风格图作为图 2。没有构图稿时只传风格图。用户另给新风格时优先采用用户参考。不要把上一张生成结果自动当作下一篇的基准，以免画风逐次偏移。

- **轮廓**：一个明确主体、一处有意义的尺度或动作对比。让暖纸留白参与构图，关键轮廓远离裁切边缘。缩到博客列表大小仍能读懂。
- **纸与光**：暖象牙纸 `#FFF0D1`，纤维、细微印刷颗粒、厚纸切边和浅接触阴影。深海蓝 `#082540` 定轮廓，工程蓝 `#20577F` 分层，少量砂金 `#E9BE80` 过渡，琥珀橙 `#E66910` 引导视线。
- **细节**：只选一类与文章有关的精细线条，沿主体结构生长。例如海流顺着鲸背，测量弧线绕支点转。不要机械重复鲸、太阳、仪表盘或电路。保留一点幽默与好奇，避免炭笔速写、霓虹科技感、塑料 3D、满屏 UI。
- **无字**：画面不放标题、字母、数字、图例、品牌标记、边框或水印；文章标题仅用于理解意图。除非用户明确要求加字。

## ImageGen 执行

读取并遵循 `imagegen-mcp` Skill。用 `edit_image` 传参考图，逐张说明角色。风格图不可用且没有任何其他参考图时，才用 `generate_image`。默认 `aspect_ratio: 4:3`、`background: opaque`、`n: 1`。每种构图单独调用；仅在明确要求时生成宽版或变体。超过 6 张先确认。工具不可用、未登录或额度用尽时说明原因，按 ImageGen 的恢复流程处理，不暗中改用程序绘图或付费 API。

用下面的短模板组装提示词，替换方括号并删去不适用项。完整双参考实例见 [与鲸同行](references/orca.md)。

```text
Use case: style-transfer. A finished wordless editorial cover for an independent essay.
Input images: [State each image's role by number. Borrow material and palette from the style reference, not its subject or layout.]
Scene: [One visible action, relationship and emotion. Describe the picture, not the essay.]
Composition: [Silhouette, scale contrast, placement, breathing room, focal point.]
Style: Mid-century scientific editorial collage. Layered midnight navy and Prussian blue cut paper on warm uncoated ivory stock. A restrained burnt-orange focal accent, muted ochre inlays. Fine print grain, crisp cut edges and shallow contact shadows. [One meaningful technical detail integrated into the form.]
Constraints: [Invariants.] A single full-bleed artwork. No text, numbers, labels, logos, frame or watermark.
```

## 保存与验收

- 输出到仓库根目录下 `Draft/<slug>-covers/<concept>-imagegen.png`，已有明确的选稿目录就沿用。用新文件名保存迭代，不覆盖。只做封面，不自动改正文、发布或提交。
- 检查生成预览和实际尺寸：无伪字、主体完整、动作关系正确、缩略图焦点清晰。发现问题时用成图做图 1，一次只改一个问题并重申保留项。不要因个人偏好自动追加候选；用户限制张数时先报告问题再询问。
- 展示预览，报告文件路径、实际尺寸和最终提示词（可链接到保存的 Markdown），便于复现。只有用户明确认可并要求纳入参考库时，才更新风格基准。
