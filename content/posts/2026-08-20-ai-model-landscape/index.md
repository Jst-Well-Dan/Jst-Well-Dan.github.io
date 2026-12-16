---
title: "2026 年 AI 大模型全景图：谁最聪明？谁又聪明又便宜？"
date: 2026-08-20
description: "用榜单、价格和实时流量三个视角，梳理 2026 年 AI 大模型市场格局与性价比。"
categories:
  - "AI与学习"
tags:
  - "AI大模型"
  - "模型评测"
  - "OpenAI"
  - "Anthropic"
  - "DeepSeek"
cover:
  image: "cover-2026-ai-model-landscape-vox-elegant.png"
---

# 2026 年 AI 大模型全景图：谁最聪明？谁又聪明又便宜？

> 数据采集日期：2026-08-16 / 2026-08-17
> 数据来源：Artificial Analysis、LiveBench、Arena（Agent Arena）、AI IQ、Vals.ai（Finance Agent v2）

> 说明：本文共五章——**AI 市场地图**、**谁最聪明？**、**谁又聪明又便宜？**、**大家实际上在用什么**、**各个 Token Plan 都是什么**。

---

## 第 1 章 · AI 市场地图

如果你打开 Artificial Analysis（artificialanalysis.ai）看一眼，会发现上面躺着上百个模型、几十家厂商，新手很容易看花眼。但只要稍微归一下类，这个"市场地图"其实很清晰——**两条主线、六大阵营**。

### 1.1 美国 / 国际闭源阵营（"豪门俱乐部"）

这几个是自带 API、自建算力、闭源收费的重型玩家，也是大多数人每天实际在用的：

![表1 · 美国/国际闭源阵营 — 豪门俱乐部](assets/tables/表1-美国国际闭源阵营-豪门俱乐部_插图版.png)

一句话概括：**"最强"二字基本在 Anthropic 和 OpenAI 之间轮流坐庄；Google 偷家靠"又快又便宜"，但是在3.5 Flash发布之后效果不佳，被戏称为北美豆包；xAI 是追赶最快的黑马，大有取代google，成为新的国外御三家。**

### 1.2 中国 / 开放模型阵营（"性价比军团"）

这一派以**开源（开放权重）**为核心策略，把"接近顶尖的智商"卖成白菜价，是整个 2024-2026 年降价的发动机：

![表2 · 中国/开放模型阵营 — 性价比军团](assets/tables/表2-中国开放模型阵营-性价比军团_插图版.png)

**DeepSeek、智谱 GLM、月之暗面 Kimi** 这三家新锐势力打的是同一种“组合拳”：**智商紧咬海外豪门、价格却只有它们的几分之一，还基本全开源、可自部署**。DeepSeek V4 Pro 的智能测试价效比被全球开发者当成标杆；GLM-5.2 是开源旗舰里最稳的选择之一；Kimi 则在通用对话和 Agent 工具调用上两开花。也正是这种“智商不差、价格真香”的组合，让这三家在中外同时收割了极高的关注度和每天都在上涨的真实使用量。

---

## 第 2 章 · 谁最聪明？

### 2.1 先认识这几个榜单平台

![表3 · 榜单平台一览](assets/tables/表3-榜单平台一览_插图版.png)

一句话总结用途：**第 2 章给你的不是一份"谁第一"的结论，而是一套工具——通过这些网站，你能随时看清当前都有哪些模型、顶尖梯队之间的差距大概有多大。**

### 2.2 从图里能读到什么

下面这张是 Artificial Analysis 的综合智力指数（把 9 项评测加权成一个 0-100 的分数），另一张是 AI IQ 把几十个 benchmark 折算成的"智商分"。图上一横条就是一个模型，一眼就能看出很多信息：

- **都有哪些模型**：图上铺开的，就是当前真正有存在感的主力——Claude、GPT、Gemini、Grok、Kimi、DeepSeek、GLM 都在。
- **智力差距有多大**：顶部梯队咬得特别紧，第一梯队之间往往只差几个百分点；但越往下，差距会一下子拉得很开。
- **"第一"往往不一样**：同一个模型在不同平台的名次是会变的——比如 Artificial Analysis 综合指数里 Claude Opus 5 排第一，AI IQ 里却是 Claude Fable 5 第一。这恰恰说明"聪明"是多维的：**别被单一榜单带偏，交叉着看一眼更靠谱。**

![Artificial Analysis Intelligence Index (17 Aug '26)](assets/Artificial Analysis Intelligence Index (17 Aug '26).png)

来源：<https://artificialanalysis.ai/>（访问于 2026-08-17）

![AI IQ](assets/image-20260817185431275.png)

来源：<https://www.aiiq.org/>（访问于 2026-08-17）

---

## 第 3 章 · 谁又聪明又便宜？

### 3.1 先懂一个词：帕累托最优

在真实世界，"更聪明"和"更便宜"往往**没法同时达到**——这就是经济学里的帕累托最优（Pareto Optimality）：

- 如果一个模型，市面上找不出另一个模型能在"智商"和"价格"两个维度上**同时**比它更好，那它就在**帕累托前沿**上，可以认为是当前某个方向的"相对最优"。
- 这条前沿是一条向右下倾斜的曲线：**更聪明的模型更贵**（点靠右上），**更便宜的选择智能更低**（点靠左下）——没有任何模型能同时又便宜又更强。**没有免费的午餐，你能做的，只是在这条曲线上挑一个最适合自己预算的点。**

下面两张都是“成本（横轴，越右越贵） vs 质量 / 聪明度（纵轴，越上越强）”的散点图。**越靠近左上方、且压在曲线最外侧的模型，就是帕累托最优点**——同样的价格里它最聪明，同样的聪明里它最便宜。你按预算在前沿上选离自己最近的那颗点就行。

![LiveBench（质量 vs 成本）](assets/image-20260817185010122.png)

来源：<https://livebench.ai/#/>（访问于 2026-08-17）

![Comparison of AI Models across Intelligence, Performance, and Price](assets/image-20260817185523343.png)

来源：<https://artificialanalysis.ai/>（访问于 2026-08-17）

### 3.2 换个视角：非编程任务，结果可能跟前面不太一样

第 2 章那些榜单大多偏“编程 + 通用推理”。但现实中大量工作不是写代码，而是**读报表、做分析、算数字**这类知识活。Vals.ai 的 Finance Agent v2 就用 927 道专家级金融问题来测这件事——结果你会发现：**在这个几乎不涉及编程的榜单上，排在前面的模型，跟前几张图并不完全重合。**

这正好再次印证：所谓“最聪明”永远是相对的，**得分场景看**——该买哪个、追求哪种聪明，也要先想清楚你的场景。

![Finance Agent v2](assets/image-20260817200145553.png)

来源：<https://www.vals.ai/benchmarks/fabv2>（访问于 2026-08-17）

### 3.3 帕累托实战：按你的预算怎么选

前面两张散点图已经把“前沿”画出来了，怎么挑？方法很简单，三步：

1. **定预算**：在横轴（成本）上画一条“你最多付这么多”的竖线；
2. **找候选**：只看这条竖线左侧的模型——买得起的就这些；
3. **选最高**：在买得起的范围里，挑纵轴（聪明度）上最高的那一颗；同一高度有好几颗就选更靠左（更便宜）的。

按这个规则，不同预算大致会落在这些位置：

- **预算充裕、就要顶配** → 最右上角那一小撮：**Claude Opus 5 / Fable 5、GPT-5.6 Sol**。智商天花板就在这，贵不贵不做讨论，它就是“更好”。
- **预算中等、追求平衡** → 前沿“性价比拐点”附近的：**Muse Spark 1.2、Gemini 3.7 Flash、GLM-5.2、DeepSeek V4 Pro**——这几个是“智商不差、价格又香”最集中的区域，也是大多数人的甜区。
- **预算很抠、跑量大** → 最左侧一长串“价格骨折、智商还够用”的：**GPT-5.6 Luna、MiniMax-M3、gpt-oss / DeepSeek Flash 这类**。量大时省下的钱是实的。

最后别忘了 3.2 给的另一条规则：**这套“选点”方法的坐标系，会随场景变**。编程、通用推理看前两张图；金融、报表这类活，要换到 Finance Agent v2 那张图上去选——前沿上的“最优解”不一样，但方法一样。

一句话：**别问“哪个最好”，先问“我的预算线划在哪、我干的是什么活”，再去图上找最高的那颗点。**

---

## 第 4 章 · 大家此刻在用什么？

前三章我们关注的是“谁聪明、谁划算”，但这里有个隐藏陷阱：**榜单上最聪明的，不等于大家正在用的。** 这一章不等滞后的季度报告，而是直接看几个会持续更新的实时平台。

先说明一个限制：没有任何公开平台能够给出全市场的绝对真实用量。下面这些数据更准确地说是不同人群的**代理指标**：LMArena 代表人类盲评偏好；API 网关榜代表接入这些网关的程序流量。把几个维度放在一起看，才能更接近“当下大家在用什么”。

### 4.1 人类主观偏好：LMArena / Chatbot Arena

LMArena 的逻辑很简单：让用户同时看到两个模型的匿名回答，再由用户投票选择更好的一个。它测的不是某一道标准题的分数，而是**真实用户在当下更愿意选择哪个模型**。

它的优点是：

- 盲评减少了品牌和模型名称带来的心理影响；
- 投票来自真实对话，而不是固定测试集；
- 榜单会随着新模型和新投票滚动变化；
- 可以切换整体、编程、数学、创意写作等不同类别。

截至本次截图，Text Arena 页面展示了数百万级投票和数百个模型。相比静态 benchmark，它更像一张“此刻用户体验”的快照。图中默认的排行榜图，还能同时看到模型分数、置信区间和不同模型之间的胜率关系。

![LMArena Text Arena 默认排行榜图](assets/lmarena-text-plots-top-20260817.png)

来源：<https://arena.ai/leaderboard/text>

**怎么评价这张表单**：它排的是“真人觉得哪个更好”的偏好分（Elo / 胜率），数据来自匿名双盲投票，天级滚动更新。作为“此刻主观体验”的探测器它很难得；但它是**偏好榜，不是用量榜**，读的时候也有三个坑：

- **排第一 ≠ 被用得最多**：便宜、快、产品入口多的模型，实际调用量往往比盲评冠军还大——受欢迎度和真实使用是两个维度；
- **相邻名次差距极小**：顶部梯队有时只差零点几分（Elo），换一批投票样本名次就会动，别把相邻几名当成“实力差距”；
- **投票人群不等于大众**：愿意来投票的更多是关注 AI 的发烧友与开发者，对中文、特定地区或小众场景的偏好覆盖有限。

一句话：**它回答“真人主观上更喜欢谁”，适合感受体验差距与口碑风向；要论“谁被调用得多”，看下一节 4.2 的流量榜。**

### 4.2 程序正在调用谁：实时 API 流量榜

如果说 LMArena 观察的是“人更喜欢谁”，那么 API 网关榜观察的就是“程序正在调用谁”。它们通常按照 token 数、请求数或消费金额排名，更新频率可以达到分钟级、小时级或日级。

#### OpenRouter：模型与任务的实时使用排行

OpenRouter 覆盖大量模型和第三方应用，适合观察跨供应商的模型使用情况。页面提供 Top Models、按任务分类、Market Share、Cost per Session 等视图。

![OpenRouter 实时模型排行](assets/openrouter-live-rankings-20260817.png)

来源：<https://openrouter.ai/rankings>

**怎么评价这张表单**：它排的是“接入 OpenRouter 的应用真实在调用谁”，核心指标是 token 量 / 请求数 / 消费额，分钟~日级更新。作为“实时”榜它很难得——跨几十家供应商、数千个模型，还能按任务和 Market Share 切片；但读的时候有三个坑：

- **它不是全球总用量**：只统计走 OpenRouter 网关的程序——App 内部自带模型、直接调 OpenAI / Anthropic 官方 API 的部分都不在里面；
- **量大 ≠ 好**：token 榜天然偏向便宜、免费额度足的模型（生成类任务会把 token 刷得很高），贵模型即使被重度使用也未必排前面——所以它更适合看“开发者对价格有多敏感”，而不是“谁更强”；
- **视图口径不同**：Top Models 按 token / 请求排，Cost per Session 按人均消费排，两者可能完全反过来；按任务切（coding / translation / embeddings）能看流量结构，但别跨任务比名次。

一句话：**它是“当下程序实际在调谁”的风向标，适合看趋势与份额；要论“谁更强”，回到第 2、3 章的评测图。**

两个维度（人类偏好 + 程序流量）放在一起，比单看任何一份滞后报告都更接近“当下大家在用什么”；但它俩不是“全球市场份额”，一个代表人气、一个代表网关流量，**不能相加**。

---

## 第 5 章 · 各个 Token Plan 都是什么？

开始动手时，很多人会晕：**每家管“额度”的计量单位根本不一样**——有的按美元用量、有的按 Credits 积分、有的按用量窗口 / 消息次数。不先把计量单位搞清楚，就没法横向比价。这一章把各家的核心套餐、额度与模型一张表讲完，再统一折算成“等效 DeepSeek 额度”来比。

![表4 · 各个Token Plan套餐对比](assets/tables/表4-各个Token Plan套餐对比_插图版.png)

### 统一怎么算？把各家额度换算成“等效 DeepSeek 额度”

先说清楚最大的坑：**下面这些数字，今天对、下周可能就错。** 三个活生生的例子：

- **DeepSeek 官方价格**：2026-08-17 刚调过价，还引入峰谷分档（高峰是离峰的 2 倍）；
- **OpenCode Go 的 DeepSeek 额度**：两周内从 $15/月调到 $30/月；
- **腾讯的积分系数表**：更新于 2026-07-14，DeepSeek 后续发布新版本、调整了价格，这张表未必同步。

所以别把“每 10 美元 ≈ 多少 token”当永恒真理，它只是一张**带日期的快照**。想比得准，记住的是**尺子（换算逻辑），不是刻度（具体数字）**。

**尺子只有一句话：把各家额度 ÷ 锚点模型当前的单价。** 选 DeepSeek V4-Flash 做锚，是因为表格里这几家要么原生支持、要么能接入，且它是相对便宜的编码级模型。套到每家，公式分别是：

- **按量 API（基线）**：额度 = 你的钱 ÷ 官方当前价（V4-Flash 离峰约 1.5 元入 / 4.5 元出，每百万）；
- **OpenCode Go**：额度 = $30（DeepSeek 信用额度）÷ 内部离峰价 $0.66/百万；
- **WorkBuddy**：额度 = 2000 积分 ÷ 官方积分系数（2026-07 版：Flash 输出 53 积分/百万 token）；
- **Qoder**：没有“积分 ↔ token”固定比例，改用次数衡量：额度 = 2000 积分 ÷（Ask 积分消耗 × 模型倍率）。

**当前刻度快照（截至 2026-08-17，仅供数量级参考）**：

![表5 · 等效DeepSeek额度换算](assets/tables/表5-等效DeepSeek额度换算_插图版.png)

（换算口径与来源：DeepSeek 官方 API 定价 2026-08-17 生效 · opencode.ai/docs/go · 腾讯 TokenPlan 积分抵扣规则见 cloud.tencent.com 文档 81316（系数表更新于 2026-07-14）· docs.qoder.com/zh/Credits、/cli/model。）

**这些结论不随价格变，可以放心记：**

1. **订阅普遍是 API 直付的 4–15 倍价值**（OpenCode、WorkBuddy、Qoder，以及上表的 Claude Pro / Codex Plus 都在这个区间），本质是“批发折扣”；按量 API 是标尺，用来量各家打了几折。
2. **比“约几倍”就行，别背“多少 token”**——倍数对一次调价不敏感，token 数一次调价就作废。
3. **三种额度类型的差别比数字更重要**：**美元池**（OpenCode）弹性大，超了还能用余额兑底；**窗口 / 消息型**（Claude Pro、Codex Plus）限死的是人肉使用节奏；**积分型**（WorkBuddy、Qoder）最不透明，但腾讯给系数、Qoder 给倍率，都能换算出量级。
4. **顶配模型（Claude Opus / Fable、GPT-5.6 Sol）在哪家都不经用**——便宜额度只够喂便宜模型，想要顶配就按量付费或单独算账。

> 一句话：**别记数字，记公式**。下次想比：打开本例里四个来源的当前价格，套上面四行公式重算一遍，五分钟搞定。

---

### 参考文献 / 数据源

**榜单与性能**
- Artificial Analysis（intelligence / agentic / pricing / 每任务成本）：https://artificialanalysis.ai/
- LiveBench：https://livebench.ai/#/
- Arena · Agent Arena：https://arena.ai/leaderboard/agent
- AI IQ：https://www.aiiq.org/
- Vals.ai · Finance Agent v2：https://www.vals.ai/benchmarks/fabv2

**使用情况——实时/当下平台（第 4 章，建议直接打开复核）**
- LMArena / Chatbot Arena（人类偏好投票，天级）：https://arena.ai/leaderboard/text
- OpenRouter（API 真实流量）：https://openrouter.ai/rankings
- 截图清单与本地文件：`assets/chapter4-live-sources.md`

**Token Plan / 定价（第 5 章）**
- Cursor Pricing / Usage Limits：https://cursor.com/pricing
- Cursor 可用模型：https://cursor.com/help/models-and-usage/available-models
- OpenCode Go：https://opencode.ai/go
- OpenCode Go 模型清单与单价：https://models.dev/providers/opencode-go · https://opencode.ai/docs/go/
- WorkBuddy Pricing：https://www.workbuddy.ai/docs/workbuddy/pricing
- WorkBuddy 积分说明：https://www.workbuddy.cn/docs/workbuddy/Credits
- Qoder 价格：https://docs.qoder.com/zh/account/pricing
- Qoder Credits / 消耗倍率：https://docs.qoder.com/zh/Credits · https://docs.qoder.com/zh/user-guide/chat/model-tier-selector
- Claude Pro 定价：https://claude.com/pricing · 说明 https://support.claude.com/en/articles/8325606-what-is-the-pro-plan
- Codex 定价与用量：https://developers.openai.com/codex/pricing · https://chatgpt.com/codex/pricing/
- 订阅 vs API 倍数参考：https://officeclaws.com/en/blog/codex-subscription-vs-api-cost · https://teamorouter.com/blogs/claude-subscription-vs-api-which-is-cheaper-2026
- DeepSeek V4 API 定价：https://api-docs.deepseek.com/zh-cn/quick_start/pricing/
