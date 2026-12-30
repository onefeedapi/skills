# Claude Code 社媒研究技能与小红书评论分析

[Download the offline skill finder · 下载离线检索器](https://github.com/onefeedapi/skills/releases/download/skill-finder-v1/choose.html) · [Inspect the source](choose.py)

Open the downloaded HTML in a browser. Search by task, review a skill and copy just its install command. The file has no analytics or auto-install. 先用以下样例试跑，不联网查询。

| Real question | Install one skill | Check with a fictional example, offline only |
|---|---|---|
| How do I timestamp a WeChat Channels transcript? 视频号转文字 | `npx skills add onefeedapi/skills --skill wechat-channels-transcript` | Convert 59800–61250 ms. The clip lasts 1.45 seconds even though it crosses a minute boundary. |
| Which Douyin Xingtu quote fits? 抖音星图报价 | `npx skills add onefeedapi/skills --skill xingtu-rate-card` | A CNY 4,000 photo offer cannot replace a 30-second video. Compare the 5,800 and 6,500 video offers against 6,000. Only the first fits. |
| Is one viral RedNote post skewing expectations? 小红书蒲公英 | `npx skills add onefeedapi/skills --skill pgy-case-median` | For 100, 120, 140 and 9,640 reads, compare a median of 130 with a mean of 2,500. |

[30 questions with individual install commands · 按问题选技能并复制单项安装命令](QUESTIONS.md)

[按任务挑选一项技能 / Choose a skill by task](FIELD-GUIDE.md) · [Dify sample workflows](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/tag/research-workflows-v1)

## 用现有数据试跑

下载 JSON 并导入 n8n，先运行内置样例，再换成脱敏数据。练习不会发起采集。另行运行 Apify 或查询实时数据可能产生费用。右栏技能用于整理后续分析。

| Task / 任务 | Saved dataset | n8n JSON | Agent skill |
|---|---|---|---|
| WeChat · article IDs | [Apify](https://apify.com/onefeedapi/wechat-official-account-articles) | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/wechat.json) | [wechat-brief](https://github.com/onefeedapi/skills/tree/main/wechat-brief) |
| RedNote · buying questions | [Apify](https://apify.com/onefeedapi/xiaohongshu-comment-export) | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/rednote.json) | [comment-themes](https://github.com/onefeedapi/skills/tree/main/comment-themes) |
| Douyin · ranked topics | [Apify](https://apify.com/onefeedapi/douyin-trends) | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/douyin.json) | [douyin-trend-brief](https://github.com/onefeedapi/skills/tree/main/douyin-trend-brief) |
| Douyin · FAQ | Manual JSON | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/douyin-faq.json) | [douyin-comment-faq](https://github.com/onefeedapi/skills/tree/main/douyin-comment-faq) |

[Try a 2-minute offline task · 按场景试用](QUICKSTART.md) · [Search locally · 本地查找](find_skill.py) · [All commands](INSTALL.md)


## 先用样例核对结果

打开技能，先核对文末的离线示例。无需配置密钥。

- [公众号文章归档](skills/wechat-article-archive/SKILL.md) — `npx skills add onefeedapi/skills --skill wechat-article-archive`
- [视频号转文字](skills/wechat-channels-transcript/SKILL.md) — `npx skills add onefeedapi/skills --skill wechat-channels-transcript`
- [小红书笔记搜索](skills/rednote-note-research/SKILL.md) — `npx skills add onefeedapi/skills --skill rednote-note-research`
- [星图达人报价](skills/xingtu-rate-card/SKILL.md) — `npx skills add onefeedapi/skills --skill xingtu-rate-card`
- [蒲公英成本趋势](skills/pgy-cost-trend/SKILL.md) — `npx skills add onefeedapi/skills --skill pgy-cost-trend`


[查看目录](https://skills.sh/onefeedapi/skills) · 不知道该装哪个？在项目目录运行 `npx skills add onefeedapi/skills --list` 查看完整清单。先阅读目标技能，只安装需要的一项。

[视频号逐字稿剪辑单 · Check cut points offline](skills/channels-cut-sheet/SKILL.md) · `npx skills add onefeedapi/skills --skill channels-cut-sheet`

[English](README.en.md) · [OneFeedAPI](README.md)

[四个离线练习 · Four offline examples](START.md) · [71 个分项安装命令 · All 71 install commands](INSTALL.md) · [编辑工作流 · Creator Desk](https://github.com/onefeedapi/creator-desk)

## 用一条样例试装技能

在项目目录运行对应命令，然后把引文发给助手。仅用样例，不联网，不需要 API Key。

### [视频号转文字](https://github.com/onefeedapi/skills/blob/main/wechat-channels-transcript/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-transcript
```

> 离线处理，不发起请求。只用以下片段，单位为毫秒。1250 到 3850「先关火」，4200 到 6400「再加水」。生成带起止时间的逐字稿，保留两句之间的停顿。

两句间隔 350 毫秒，不能合并时间轴。

### [抖音星图达人报价](https://github.com/onefeedapi/skills/blob/main/xingtu-rate-card/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-rate-card
```

> 离线处理，不发起请求。预算 5000 元。甲报价 4500 元，另收授权费 800 元。乙按销售额收取 12%，成交额未知。哪份报价能确认在预算内？

甲合计 5300 元，超支 300 元。乙缺少成交额，无法确认。

### [小红书蒲公英达人案例](https://github.com/onefeedapi/skills/blob/main/pgy-case-median/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

> 离线处理，不发起请求。同类笔记的编号和阅读量为 A 0、B 100、B 100、C 140、D 9600、E 缺失。去重后分别计算均值和中位数，说明缺失值如何处理。

保留零值，排除缺失，4 条有效样本的均值为 2460，中位数为 120。

[71 个研究技能](https://github.com/onefeedapi/skills/blob/main/INSTALL.md) · [5 个离线编辑技能](https://github.com/onefeedapi/creator-desk)

## 按需安装单个技能

在项目目录选择下表中的一个技能名。安装不会发起数据查询。使用已有数据可离线分析，实时查询须另行确认费用。

```sh
npx skills add onefeedapi/skills --skill wechat-article-archive
```

| 任务 | --skill | 接口 |
|---|---|---|
| [公众号文章批量导出 Markdown 和 CSV](skills/wechat-article-archive/SKILL.md) | `wechat-article-archive` | [中文](https://onefeedapi.com/zh/apis/wechat_mp/articles/export/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-article-archive) |
| [公众号文章阅读与分享表现](skills/wechat-article-engagement/SKILL.md) | `wechat-article-engagement` | [中文](https://onefeedapi.com/zh/apis/wechat_mp/articles/metrics/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-article-engagement) |
| [视频号评论购买咨询分类](skills/wechat-channels-buying-questions/SKILL.md) | `wechat-channels-buying-questions` | [中文](https://onefeedapi.com/zh/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-channels-buying-questions) |
| [抖音账号作品清单与发布频率](skills/douyin-posting-cadence/SKILL.md) | `douyin-posting-cadence` | [中文](https://onefeedapi.com/zh/apis/douyin/users/videos/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-posting-cadence) |
| [抖音星图达人粉丝画像匹配](skills/xingtu-audience-fit/SKILL.md) | `xingtu-audience-fit` | [中文](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/audience/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-audience-fit) |
| [小红书蒲公英涨粉趋势复盘](skills/pgy-follower-growth/SKILL.md) | `pgy-follower-growth` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-follower-growth) |
| [小红书蒲公英种草热门笔记选题](skills/rednote-seeding-board/SKILL.md) | `rednote-seeding-board` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/notes/trending/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-seeding-board) |
| [抖音巨量算数关联词选题](skills/douyin-related-keywords/SKILL.md) | `douyin-related-keywords` | [中文](https://onefeedapi.com/zh/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-related-keywords) |
| [B站视频评论勘误清单](skills/bilibili-comment-errata/SKILL.md) | `bilibili-comment-errata` | [中文](https://onefeedapi.com/zh/apis/bilibili/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=bilibili-comment-errata) |
| [YouTube 评论字幕与语言需求](skills/youtube-comment-localization/SKILL.md) | `youtube-comment-localization` | [中文](https://onefeedapi.com/zh/apis/youtube/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=youtube-comment-localization) |
| [微信指数热点异常日分析](skills/wechat-index-spikes/SKILL.md) | `wechat-index-spikes` | [中文](https://onefeedapi.com/zh/apis/wechat/index/keywords/history/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-index-spikes) |
| [小红书蒲公英搜索趋势与笔记供给](skills/pgy-demand-trend/SKILL.md) | `pgy-demand-trend` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/keywords/history/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-demand-trend) |
| [蒲公英前后序搜索词分析](skills/pgy-search-journey/SKILL.md) | `pgy-search-journey` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/keywords/related/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-search-journey) |
| [蒲公英相似达人候选清单](skills/pgy-creator-alternatives/SKILL.md) | `pgy-creator-alternatives` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/related/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-creator-alternatives) |
| [小红书商品分规格差评分析](skills/rednote-review-variants/SKILL.md) | `rednote-review-variants` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-review-variants) |
| [小红书图文笔记逐图文字提取](skills/rednote-image-ocr/SKILL.md) | `rednote-image-ocr` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/notes/text/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-image-ocr) |
| [小红书主页置顶笔记复盘](skills/rednote-pinned-audit/SKILL.md) | `rednote-pinned-audit` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/users/notes/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-pinned-audit) |
| [星图达人合作报价对比](skills/xingtu-rate-card/SKILL.md) | `xingtu-rate-card` | [中文](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/rates/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-rate-card) |
| [抖音星图带货表现解读](skills/xingtu-commerce-report/SKILL.md) | `xingtu-commerce-report` | [中文](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/conversion/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-commerce-report) |
| [抖音星图视频完播率复盘](skills/xingtu-completion-audit/SKILL.md) | `xingtu-completion-audit` | [中文](https://onefeedapi.com/zh/apis/douyin/xingtu/videos/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-completion-audit) |
| [巨量算数关键词人群 TGI](skills/douyin-keyword-tgi/SKILL.md) | `douyin-keyword-tgi` | [中文](https://onefeedapi.com/zh/apis/douyin/index/keywords/audience/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-keyword-tgi) |
| [抖音视频批量播放量核对](skills/douyin-batch-metrics/SKILL.md) | `douyin-batch-metrics` | [中文](https://onefeedapi.com/zh/apis/douyin/videos/metrics/batch/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-batch-metrics) |
| [抖音直播间开播状态核对](skills/douyin-live-check/SKILL.md) | `douyin-live-check` | [中文](https://onefeedapi.com/zh/apis/douyin/lives/search/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-live-check) |
| [公众号近三日热门文章选题](skills/wechat-trending-brief/SKILL.md) | `wechat-trending-brief` | [中文](https://onefeedapi.com/zh/apis/wechat_mp/articles/trending/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-trending-brief) |
| [公众号精选留言追问整理](skills/wechat-editorial-questions/SKILL.md) | `wechat-editorial-questions` | [中文](https://onefeedapi.com/zh/apis/wechat_mp/articles/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-editorial-questions) |
| [视频号直播回放排期复盘](skills/wechat-replay-schedule/SKILL.md) | `wechat-replay-schedule` | [中文](https://onefeedapi.com/zh/apis/wechat_channels/users/live_replays/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-replay-schedule) |
| [视频号合集课程目录](skills/wechat-series-index/SKILL.md) | `wechat-series-index` | [中文](https://onefeedapi.com/zh/apis/wechat_channels/collections/videos/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-series-index) |
| [视频号互动数据快照对账](skills/wechat-channels-snapshot/SKILL.md) | `wechat-channels-snapshot` | [中文](https://onefeedapi.com/zh/apis/wechat_channels/videos/metrics/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-channels-snapshot) |
| [微博转发观点分析](skills/weibo-repost-context/SKILL.md) | `weibo-repost-context` | [中文](https://onefeedapi.com/zh/apis/weibo/posts/reposts/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=weibo-repost-context) |
| [B站热门视频收藏与投币对比](skills/bilibili-save-signals/SKILL.md) | `bilibili-save-signals` | [中文](https://onefeedapi.com/zh/apis/bilibili/videos/trending/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=bilibili-save-signals) |
| [YouTube 社区帖子互动形式分析](skills/youtube-community-poll/SKILL.md) | `youtube-community-poll` | [中文](https://onefeedapi.com/zh/apis/youtube/channels/posts/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=youtube-community-poll) |

其他常用技能

- [`wechat-channels-transcript`](skills/wechat-channels-transcript/SKILL.md)
- [`xingtu-content-fit`](skills/xingtu-content-fit/SKILL.md)
- [`pgy-cost-trend`](skills/pgy-cost-trend/SKILL.md)
- [`douyin-keyword-index`](skills/douyin-keyword-index/SKILL.md)
- [`bilibili-danmaku-review`](skills/bilibili-danmaku-review/SKILL.md)

评论分析从一篇笔记开始。让助手列出样本数和未能分类的评论，再挑出有证据支持的问题。需要比较两组笔记时，先固定时间范围和每篇取样页数。

## 示例与结果核对

打开[评论分析技能](skills/comment-themes/SKILL.md)，在已配置 MCP 的客户端中先做参数检查。
> 只查看 xiaohongshu.notes.comments.list 的入参和费用，列出必填项后停止，不查询真实数据。

用于核对操作的目录字段节选，价格请读取当前回执。
```json
{
  "id": "xiaohongshu.notes.comments.list",
  "path": "/v1/xiaohongshu/notes/comments/list",
  "method": "GET"
}
```

## 相关接口与参数

- [抖音巨量算数关键词热度趋势 · douyin-keyword-index](https://onefeedapi.com/zh/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [抖音热榜 · douyin-trend-brief](https://onefeedapi.com/zh/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [抖音视频评论 · douyin-comment-faq](https://onefeedapi.com/zh/apis/douyin/videos/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [抖音视频详情 · douyin-video-review](https://onefeedapi.com/zh/apis/douyin/videos/get/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [抖音视频搜索 · competitor-monitor](https://onefeedapi.com/zh/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [抖音星图达人内容分布 · xingtu-content-fit](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [抖音星图达人搜索 · creator-shortlist](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [微信搜一搜视频号视频搜索 · wechat-channels-scan](https://onefeedapi.com/zh/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [视频号视频转文字（逐字稿） · wechat-channels-transcript](https://onefeedapi.com/zh/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [微信公众号文章列表 · wechat-brief](https://onefeedapi.com/zh/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [微信公众号账号搜索 · wechat-account-finder](https://onefeedapi.com/zh/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [小红书笔记评论 · comment-themes](https://onefeedapi.com/zh/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [小红书笔记搜索 · competitor-monitor, rednote-note-research](https://onefeedapi.com/zh/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [小红书蒲公英博主核心数据趋势 · pgy-cost-trend](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)
- [小红书蒲公英博主搜索 · rednote-creator-budget](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_zh)

仅使用已授权的公开数据。样例中的记录是虚构的。实时请求可能计费，翻页前请查看单次费用并设置预算。

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_zh&capability=wechat.posts.search) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_zh)

## 10 个专题工作流 · Research workflows

- [微信公众号报道溯源](skills/wechat-coverage-ledger/SKILL.md) · `npx skills add onefeedapi/skills --skill wechat-coverage-ledger`
- [微信公众号原文核查](skills/wechat-claim-check/SKILL.md) · `npx skills add onefeedapi/skills --skill wechat-claim-check`
- [公众号精选留言勘误](skills/wechat-reader-corrections/SKILL.md) · `npx skills add onefeedapi/skills --skill wechat-reader-corrections`
- [视频号评论答疑缺口](skills/channels-answer-gaps/SKILL.md) · `npx skills add onefeedapi/skills --skill channels-answer-gaps`
- [抖音售后对话复盘](skills/douyin-support-thread/SKILL.md) · `npx skills add onefeedapi/skills --skill douyin-support-thread`
- [B站教程版本兼容表](skills/bilibili-version-notes/SKILL.md) · `npx skills add onefeedapi/skills --skill bilibili-version-notes`
- [抖音连载缺集检查](skills/douyin-series-gaps/SKILL.md) · `npx skills add onefeedapi/skills --skill douyin-series-gaps`
- [星图达人关键词与商单匹配](skills/xingtu-brief-vocabulary/SKILL.md) · `npx skills add onefeedapi/skills --skill xingtu-brief-vocabulary`
- [蒲公英达人案例中位数](skills/pgy-case-median/SKILL.md) · `npx skills add onefeedapi/skills --skill pgy-case-median`
- [小红书与抖音搜索联想对照](skills/rednote-douyin-intent/SKILL.md) · `npx skills add onefeedapi/skills --skill rednote-douyin-intent`

本仓库的技能及配套文档采用 [MIT 许可证](LICENSE)。API 服务和返回数据另有使用条件。
