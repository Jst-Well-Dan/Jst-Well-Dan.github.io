# 解释型插图案例

下面三个案例来自《一个人管400个AI任务？使用AI的天花板在哪里？》。提示词为可复用的精简整理版，不是历史工具调用的逐字日志。生成时替换主题并明确参考图角色；不能默认这些历史图片已经得到用户审美认可。

共享风格参考：[style.jpg](../../dans-cover/assets/style.jpg)。以下成图路径相对仓库根目录，不是运行依赖；缺失不影响 Skill 使用。三张历史输出均为约 16:9、1672 × 941。

## 1．人只卡两头：执行与例外回报

- 插入锚点：第一章“决策成本被压到了最低”之后。
- 解释对象：人设定目标和标准，AI 内部接力执行与检查，遇到重大不确定性才找人，最后由人验收。
- 形式：同一任务从左到右的三阶段流程。
- 历史成图：`Draft/inline-agent-to-agent-explained.png`。

```text
Create a concrete explanatory editorial illustration, landscape 16:9, not an abstract cover. Image 1 is ONLY a material and color reference: ivory paper, shallow navy and blue paper relief, selective orange. Do not copy its portrait or ornamental diagrams.
Show one website-building task in three spacious panels. LEFT: a developer prepares a brief containing a webpage wireframe, three checkboxes and a rejected earlier design. CENTER: software workspaces turn the wireframe into code and a working webpage, then test it. A failed-test card loops back to implementation. One orange question-mark card alone routes back to the developer to request a decision. RIGHT: the same developer reviews the completed webpage and a visual test report.
Maintain the same webpage design throughout. The developer's repeated appearances show different stages, not different workers. Few clear arrows: normal work advances; failed checks return to implementation; exceptional uncertainty returns to the person. Humans set direction and accept results, software handles execution and rework.
No words, numbers, titles, logos or watermark. Checkmarks, crosses and a question mark are allowed. Opaque warm ivory background, fine paper fibers, readable concrete screens and generous spacing.
```

**检查重点**：失败回到实现，而非直接进入验收；异常找人不能被画成所有任务都要找人；图中多个屏幕属于流程，不是多个“部门员工”。

## 2．四人团队：产品反馈闭环

- 插入锚点：第二章“开创出 ADE 新赛道”之后。
- 解释对象：小团队集中判断需求，AI 承担执行，真实使用反馈指导下一轮迭代。
- 形式：团队 → 软件执行链 → 用户 → 团队。
- 历史成图：`Draft/inline-four-person-army-explained.png`。
- 事实边界：通用协作示意，不能称为真实 Orca 团队或真实办公室。

```text
Create a concrete explanatory editorial illustration, landscape 16:9. Image 1 is ONLY a palette and paper-material reference, not a subject reference.
LEFT: exactly four ordinary people share one compact table, examining a software prototype, feedback screenshots and a circled interface issue together. CENTER: a clear chain of four software workspaces shows wireframe, implementation, testing and checked release. Failed tests loop briefly back to implementation. The same simple webpage layout appears throughout. RIGHT: two users use the shipped product on laptop and phone. One feedback arrow returns from users to the team's feedback cards below the workflow.
The team makes product decisions; software handles routine implementation and checks. This is a generic illustration, not a real office portrait. Concrete objects, calm natural poses and clear separation. No monumental buildings, army metaphor or decorative circuitry.
Warm ivory paper, layered navy and blue shapes, restrained orange decision accents, soft contact shadows. No titles, words, numbers, logos or watermark; use pictorial UI, checks and meaningful arrows.
```

**检查重点**：团队恰好四人，终端用户与团队在空间上分开；反馈箭头回到需求判断，不绕过团队直接修改产品；自动测试失败不能被当成成功发布。

## 3．实测补位：测试通过但不好用

- 插入锚点：第三章“哪些地方必须由人来兜底和补位”之后。
- 解释对象：自动检查并不能替代真实情境中的使用判断。
- 形式：同一表单的电脑端与手机端对比。
- 历史成图：`Draft/inline-chasm-decision-explained.png`。
- 事实边界：键盘遮挡按钮是帮助理解的示例，不是原文报道的真实 Bug。

```text
Create a concrete two-scene explanatory editorial illustration, landscape 16:9. Image 1 is ONLY a palette and paper-material reference.
LEFT: a developer's laptop displays a simple form with three input fields and a large orange submit button. Beside it, an automated checklist shows code build, page load and basic form validation passing, represented with icons and checks.
RIGHT: the same developer tests the same form on a large visible phone. An opened on-screen keyboard overlaps the orange submit button so only its upper edge remains visible and it cannot be pressed. Clearly show the overlap, not merely a circle around an intact button. Keyboard keys are blank shapes. A pencil circles the obstructed area. A screenshot feedback card travels by one return arrow to the software workspace for correction.
The contrast is passing routine checks versus discovering a real-use problem. Keep project and person consistent; make the phone large enough to understand the failure. Calm observer, no abstract chasm, bridge or brain metaphor.
Opaque ivory paper, shallow navy/blue cut-paper layers, orange issue accent, subtle grain and shadows. No titles, words, letters, numbers, logos or watermark. Pictorial icons, checks and one meaningful feedback arrow only.
```

**检查重点**：手机键盘必须明显遮住可操作区域。历史版本的按钮遮挡表现较轻，不能因出现橙色圈注就认定问题已经表达准确；复用时尤其要检查。若用户要求进一步精修，只修键盘与按钮的遮挡关系，不重新改变整幅构图。
