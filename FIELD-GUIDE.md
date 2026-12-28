# Choose a skill by task · 按任务安装

Pick one command. Inspect its SKILL.md before installing. For the examples below, tell the agent “Use only my pasted sample. No network, no live calls.” For live work, preview the price and approve a budget separately.

只安装需要的一项。试用时先说明“仅处理我粘贴的样例，不联网，不调用接口”。不要把密钥或任务凭据粘贴到对话里。

[Dify workflows for the first three tasks](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/tag/research-workflows-v1) · [All skills](INSTALL.md)

## 视频号转文字与剪辑 / WeChat Channels transcripts

Use an existing transcript for a cut sheet. If you only have a job token, resume in the original client.

> 给我 59.8 到 61.25 秒这段的剪辑起止点。没有时间戳的段落单独列出。

| Skill | Install one / 单项安装 |
|---|---|
| [视频号转文字与时间戳](skills/wechat-channels-transcript/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-channels-transcript` |
| [视频号逐字稿剪辑单](skills/channels-cut-sheet/SKILL.md) | `npx skills add onefeedapi/skills --skill channels-cut-sheet` |
| [视频号合集课程目录](skills/wechat-series-index/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-series-index` |
| [视频号直播回放排期复盘](skills/wechat-replay-schedule/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-replay-schedule` |

## 星图投放 / Douyin Xingtu creator selection

Check the deliverable before ranking quotes. Audience fit and completion rate answer separate questions.

> 预算 5000 元，图文 3200，视频 5400。只比较视频，标明超出多少。

| Skill | Install one / 单项安装 |
|---|---|
| [星图达人合作报价对比](skills/xingtu-rate-card/SKILL.md) | `npx skills add onefeedapi/skills --skill xingtu-rate-card` |
| [抖音星图达人粉丝画像匹配](skills/xingtu-audience-fit/SKILL.md) | `npx skills add onefeedapi/skills --skill xingtu-audience-fit` |
| [抖音星图达人内容匹配](skills/xingtu-content-fit/SKILL.md) | `npx skills add onefeedapi/skills --skill xingtu-content-fit` |
| [星图达人关键词与商单匹配](skills/xingtu-brief-vocabulary/SKILL.md) | `npx skills add onefeedapi/skills --skill xingtu-brief-vocabulary` |
| [抖音星图视频完播率复盘](skills/xingtu-completion-audit/SKILL.md) | `npx skills add onefeedapi/skills --skill xingtu-completion-audit` |
| [抖音星图带货表现解读](skills/xingtu-commerce-report/SKILL.md) | `npx skills add onefeedapi/skills --skill xingtu-commerce-report` |

## 蒲公英选人 / Pugongying costs and comparable creators

Compare recent costs within one campaign type. Check comparable cases before looking for alternatives.

> 三篇同类笔记阅读量为 100、120、5400。用中位数说明通常表现，并列出异常值。

| Skill | Install one / 单项安装 |
|---|---|
| [小红书蒲公英成本趋势](skills/pgy-cost-trend/SKILL.md) | `npx skills add onefeedapi/skills --skill pgy-cost-trend` |
| [蒲公英达人案例中位数](skills/pgy-case-median/SKILL.md) | `npx skills add onefeedapi/skills --skill pgy-case-median` |
| [蒲公英相似达人候选清单](skills/pgy-creator-alternatives/SKILL.md) | `npx skills add onefeedapi/skills --skill pgy-creator-alternatives` |
| [小红书蒲公英涨粉趋势复盘](skills/pgy-follower-growth/SKILL.md) | `npx skills add onefeedapi/skills --skill pgy-follower-growth` |

## 搜索需求 / RedNote and Douyin search intent

Separate interest, content supply and audience concentration. A high TGI alone does not measure audience size.

> 搜索量涨了 20%，笔记量涨了 50%。列出还缺哪些信息才能判断供需。

| Skill | Install one / 单项安装 |
|---|---|
| [小红书蒲公英搜索趋势与笔记供给](skills/pgy-demand-trend/SKILL.md) | `npx skills add onefeedapi/skills --skill pgy-demand-trend` |
| [蒲公英前后序搜索词分析](skills/pgy-search-journey/SKILL.md) | `npx skills add onefeedapi/skills --skill pgy-search-journey` |
| [小红书与抖音搜索联想对照](skills/rednote-douyin-intent/SKILL.md) | `npx skills add onefeedapi/skills --skill rednote-douyin-intent` |
| [抖音巨量算数关键词趋势](skills/douyin-keyword-index/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-keyword-index` |
| [巨量算数关键词人群 TGI](skills/douyin-keyword-tgi/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-keyword-tgi` |
| [抖音巨量算数关联词选题](skills/douyin-related-keywords/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-related-keywords` |
| [小红书蒲公英种草热门笔记选题](skills/rednote-seeding-board/SKILL.md) | `npx skills add onefeedapi/skills --skill rednote-seeding-board` |

## 视频号评论 / Channels audience questions

Use two snapshots to measure change. Use the original thread to decide whether the question was answered.

> 把“有大码吗”“怎么退款”“在哪买”按购买前后分类，标出未答复项。

| Skill | Install one / 单项安装 |
|---|---|
| [视频号评论答疑缺口](skills/channels-answer-gaps/SKILL.md) | `npx skills add onefeedapi/skills --skill channels-answer-gaps` |
| [视频号评论购买咨询分类](skills/wechat-channels-buying-questions/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-channels-buying-questions` |
| [视频号互动数据快照对账](skills/wechat-channels-snapshot/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-channels-snapshot` |

## 抖音运营 / Douyin publishing checks

Audit the export for missing episodes before inferring a posting gap. Live status is a separate check.

> 清单有第 1、2、4 集。标出缺口，保留可能是翻页不完整的解释。

| Skill | Install one / 单项安装 |
|---|---|
| [抖音连载缺集检查](skills/douyin-series-gaps/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-series-gaps` |
| [抖音账号作品清单与发布频率](skills/douyin-posting-cadence/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-posting-cadence` |
| [抖音视频批量播放量核对](skills/douyin-batch-metrics/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-batch-metrics` |
| [抖音直播间开播状态核对](skills/douyin-live-check/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-live-check` |
| [抖音售后对话复盘](skills/douyin-support-thread/SKILL.md) | `npx skills add onefeedapi/skills --skill douyin-support-thread` |

## 公众号 / WeChat article research

Archive the originals before reviewing claims. Treat selected comments as a partial sample.

> 同一篇报道被三家转载，保留每个来源，找出最早可核实的引用。

| Skill | Install one / 单项安装 |
|---|---|
| [公众号文章批量导出 Markdown 和 CSV](skills/wechat-article-archive/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-article-archive` |
| [微信公众号报道溯源](skills/wechat-coverage-ledger/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-coverage-ledger` |
| [微信公众号原文核查](skills/wechat-claim-check/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-claim-check` |
| [公众号文章阅读与分享表现](skills/wechat-article-engagement/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-article-engagement` |
| [公众号精选留言追问整理](skills/wechat-editorial-questions/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-editorial-questions` |
| [公众号精选留言勘误](skills/wechat-reader-corrections/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-reader-corrections` |
| [微信指数热点异常日分析](skills/wechat-index-spikes/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-index-spikes` |
| [公众号近三日热门文章选题](skills/wechat-trending-brief/SKILL.md) | `npx skills add onefeedapi/skills --skill wechat-trending-brief` |

## 小红书与微博 / Product feedback and reposts

Preserve image order for OCR. Keep pinned material separate from recent posts and quoted text separate from the author’s opinion.

> 把大号与小号的差评分开，未说明型号的保留在未知组。

| Skill | Install one / 单项安装 |
|---|---|
| [小红书商品分规格差评分析](skills/rednote-review-variants/SKILL.md) | `npx skills add onefeedapi/skills --skill rednote-review-variants` |
| [小红书图文笔记逐图文字提取](skills/rednote-image-ocr/SKILL.md) | `npx skills add onefeedapi/skills --skill rednote-image-ocr` |
| [小红书主页置顶笔记复盘](skills/rednote-pinned-audit/SKILL.md) | `npx skills add onefeedapi/skills --skill rednote-pinned-audit` |
| [微博转发观点分析](skills/weibo-repost-context/SKILL.md) | `npx skills add onefeedapi/skills --skill weibo-repost-context` |

## 教程维护 / Bilibili and YouTube tutorials

Separate corrections from version differences. Use time-coded reactions to locate confusing steps.

> 两条评论说新版找不到按钮，另一条请求英文字幕。按版本问题和语言需求拆分。

| Skill | Install one / 单项安装 |
|---|---|
| [B站教程版本兼容表](skills/bilibili-version-notes/SKILL.md) | `npx skills add onefeedapi/skills --skill bilibili-version-notes` |
| [B站视频评论勘误清单](skills/bilibili-comment-errata/SKILL.md) | `npx skills add onefeedapi/skills --skill bilibili-comment-errata` |
| [B站弹幕反馈复盘](skills/bilibili-danmaku-review/SKILL.md) | `npx skills add onefeedapi/skills --skill bilibili-danmaku-review` |
| [B站热门视频收藏与投币对比](skills/bilibili-save-signals/SKILL.md) | `npx skills add onefeedapi/skills --skill bilibili-save-signals` |
| [YouTube 评论字幕与语言需求](skills/youtube-comment-localization/SKILL.md) | `npx skills add onefeedapi/skills --skill youtube-comment-localization` |
| [YouTube 社区帖子互动形式分析](skills/youtube-community-poll/SKILL.md) | `npx skills add onefeedapi/skills --skill youtube-community-poll` |
