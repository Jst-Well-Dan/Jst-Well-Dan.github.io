---
name: dans-illustrate
description: 为 Dan 的博客生成、精修并按需插入解释型正文插图。围绕相邻段落，用具体场景、步骤、对比与反馈回路降低理解成本，复用蓝橙纸雕美学。适用于“给每章配图”“用插图解释这段话”“生成正文插图并插入”“重写插图提示词”。不用于封面、精确数据图或复杂架构图。
---

# Dan 的正文插图

**不是把文字画得漂亮，而是让读者少读一遍文字，也能理解它。** 封面定调，正文图解释。不要把正文插图画成缩小版封面。

## 默认与依赖

- 每个选定解释点一张；16:9 横版、不透明 PNG、无标题、无大段文字。用户最新要求优先。
- 同仓库依赖：[dans-cover](../dans-cover/SKILL.md) 的视觉规范及 [风格图](../dans-cover/assets/style.jpg)。只继承纸感、蓝橙配色与浅层投影，不继承封面的隐喻策略、4:3 比例或密集装饰。无需复制风格资产。
- 相对路径从本 Skill 目录解析，传工具前转成绝对路径。读上面的视觉规范并查看风格图。缺失时先采用用户提供的参考；没有参考则说明限制，用已知画风文字描述，不声称风格已对齐。
- Raster 插图使用 `imagegen-mcp`，先读取其 Skill 并遵循工具、额度、登录与保存规则。需要精确节点关系的架构图或数值图不适用本 Skill：建议改用确定性图表工具，不用 ImageGen 猜结构或数据，也不用程序画占位图冒充生成结果。

## 1．选解释点

读取全文与已有图片，辨认每章观点以及图片前后的段落。每张图先给出一句面向用户的简短计划：

> 插在「具体段落」之后 → 解释「一个概念」→ 看完应理解「一个结论」。

- 原文中的动作与因果优先，不机械插在标题后或按字数均分。图片解释前面的内容，不提前引入下一段尚未讲述的比喻。
- 用户要求每章一张时按章安排；章节过短或内容重复时提出合并建议，不擅自漏章。未指定数量时选择少量必要解释点，不默认给所有段落配图。
- 要建议或提示词就只给方案，不消耗额度。明确要求生成就按已知内容执行，不重复确认已选方案；明确要求插入或此前已授权替换时才修改文章。缺少稿件等关键输入才询问。
- 说明性案例可以补充，但不能编造文章事实。例如“键盘挡住按钮”是通用示例，不是 Orca 的真实故障；人物场景也不是其真实办公室。可能混淆时在交付说明或获准的图注中注明“示意”，不要擅改正文。

## 2．选表现形式

| 要解释的内容 | 合适的画面 |
|---|---|
| 执行过程 | 同一任务的步骤、交接、少量反馈箭头 |
| 两种方法的区别 | 同一对象的左右对比，其他条件保持一致 |
| 故障与修正 | 可见故障 → 人的介入 → 具体修正或回传 |
| 职责边界 | 自动完成的工作与需要人判断的节点 |
| 抽象结论 | 一个能被直观看懂的具体使用案例 |

不要每张都画“人物＋电脑＋箭头”。按主题选择真实可辨认的物件。每张只讲一个主要关系，优先用 2–4 个可辨场景。删掉无意义的太阳、线路、仪表盘、建筑和象征物。视觉密度必须低于被解释的文字。

默认用物件、图标、勾叉表达，禁止伪字。若无字会让职责、顺序无法区分，先建议少量功能标签，得到同意再加入；不为了无字堆更多图标。用户明确要求无字时保持无字。

## 3．提示词与生成

先读 [案例与检查要点](references/examples.md)，选相关形式，不照抄主题。提示词描述可见动作，不只复述抽象观点。

```text
Use case: style-transfer. A concrete explanatory editorial illustration for an essay, not a conceptual cover.
Image 1: material and color reference ONLY. Borrow warm ivory paper, shallow navy/blue cut-paper layers and restrained orange accents. Do not copy its subject or decorative diagrams.
Learning goal: [One conclusion the reader should understand.]
Scene: [Concrete objects and visible actions; sequence or contrast.]
Composition: [Reading order, spacing, focal issue; only meaningful arrows.]
Continuity: [Same person/project/interface across panels; exact counts if relevant.]
Constraints: [What must be visibly correct; distinguish a generic example from an actual event.]
No titles, words, letters, numbers, logos or watermark. Simple pictorial icons, checkmarks and meaningful arrows are allowed.
```

只传风格图时使用 `edit_image` 并声明仅作风格参考；精修时成图做图 1、风格参考做图 2，明确只改什么、保留什么。默认 `aspect_ratio: 16:9`、`background: opaque`、`n: 1`。每种独立构图单独调用，不自动多抽候选。超过 6 张先确认。服务决定实际分辨率，不能预先承诺像素数；需要指定尺寸时另存缩放版，保留原图。

## 4．检查解释是否成立

检查返回预览，必要时打开原图，不能只检查美观：

- 人数、物件、箭头方向和回路是否正确？自动执行与人的决策是否分清？
- 不同场景是否确实是同一个项目？画面有没有悄悄改变对比条件？
- 声称“遮挡按钮”，图中是否真的遮挡，而非仅画一个圈？
- 是否出现多余角色、伪字、暗示错误因果的装饰连线？
- 缩小到文章阅读宽度，关键问题能否看清？读者是否还需要解谜？
- 案例是否被误画成事实、真实身份或精确统计？

不满足解释目标就不要称为已通过。需要修正时，以成图为输入一次改一个问题并保持其余内容；遵守用户张数和 ImageGen 额度限制，不无上限重试。暂时无法修正则报告具体不足，不用含糊描述掩盖。

## 5．保存、插入与交付

1. 图片保存在目标 Markdown 同目录（草稿或现有 Page Bundle），如 `inline-<article-slug>-<concept>.png`。有既有命名则沿用。新版本使用 `-v2` 等新文件名，不覆盖或删除旧图。
2. 把实际使用的完整提示词、参考图路径、输出路径、实际尺寸及插入锚点记入同目录的 `illustration-<article-slug>-prompts.md`。不把示意场景的细节写回文章当事实。
3. 获准插入时重新读取文章，用唯一段落锚点做最小编辑。只增改图片行，不改正文、标题、front matter 或封面。使用 `![简洁且准确的内容说明](相对文件名.png)`；替代文字只描述实际画面，不用解释目标冒充可见结果。
4. 验证所有图片引用存在、图片可解码、比例符合预期、每个选定解释点只有一张新图。核对修改前后，除计划中的图片引用外正文保持不变。未授权时不自动发布、提交、推送。
5. 展示预览，简述每张解释什么、插在哪里，报告图片、提示词文件和文章路径。说明未解决的视觉问题及未执行的发布操作。用户只要出图时不修改文章。
