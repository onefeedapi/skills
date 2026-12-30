# Social research skills for Claude Code and RedNote comment analysis

[Download the offline skill finder · 下载离线检索器](https://github.com/onefeedapi/skills/releases/download/skill-finder-v1/choose.html) · [Inspect the source](choose.py)

Open the downloaded HTML in a browser. Search by task, review a skill and copy just its install command. The file has no analytics or auto-install. 先用以下样例试跑，不联网查询。

| Real question | Install one skill | Check with a fictional example, offline only |
|---|---|---|
| How do I timestamp a WeChat Channels transcript? 视频号转文字 | `npx skills add onefeedapi/skills --skill wechat-channels-transcript` | Convert 59800–61250 ms. The clip lasts 1.45 seconds even though it crosses a minute boundary. |
| Which Douyin Xingtu quote fits? 抖音星图报价 | `npx skills add onefeedapi/skills --skill xingtu-rate-card` | A CNY 4,000 photo offer cannot replace a 30-second video. Compare the 5,800 and 6,500 video offers against 6,000. Only the first fits. |
| Is one viral RedNote post skewing expectations? 小红书蒲公英 | `npx skills add onefeedapi/skills --skill pgy-case-median` | For 100, 120, 140 and 9,640 reads, compare a median of 130 with a mean of 2,500. |

[30 questions with individual install commands · 按问题选技能并复制单项安装命令](QUESTIONS.md)

[按任务挑选一项技能 / Choose a skill by task](FIELD-GUIDE.md) · [Dify sample workflows](https://github.com/onefeedapi/dify-plugin-onefeedapi/releases/tag/research-workflows-v1)

## Work with a saved export

Import the JSON file into n8n and run the sample first. The tutorial uses local data. Starting a separate Apify run or fetching live data can incur charges. Use the linked skill to interpret the results.

| Task / 任务 | Saved dataset | n8n JSON | Agent skill |
|---|---|---|---|
| WeChat · article IDs | [Apify](https://apify.com/onefeedapi/wechat-official-account-articles) | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/wechat.json) | [wechat-brief](https://github.com/onefeedapi/skills/tree/main/wechat-brief) |
| RedNote · buying questions | [Apify](https://apify.com/onefeedapi/xiaohongshu-comment-export) | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/rednote.json) | [comment-themes](https://github.com/onefeedapi/skills/tree/main/comment-themes) |
| Douyin · ranked topics | [Apify](https://apify.com/onefeedapi/douyin-trends) | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/douyin.json) | [douyin-trend-brief](https://github.com/onefeedapi/skills/tree/main/douyin-trend-brief) |
| Douyin · FAQ | Manual JSON | [Tutorial](https://github.com/onefeedapi/n8n-nodes-onefeedapi/blob/main/examples/tutorials/douyin-faq.json) | [douyin-comment-faq](https://github.com/onefeedapi/skills/tree/main/douyin-comment-faq) |

[Try a 2-minute offline task · 按场景试用](QUICKSTART.md) · [Search locally · 本地查找](find_skill.py) · [All commands](INSTALL.md)


## Try a workflow with sample data

Open a skill and try the offline check before connecting an account.

- [WeChat article archive](skills/wechat-article-archive/SKILL.md) — `npx skills add onefeedapi/skills --skill wechat-article-archive`
- [WeChat Channels transcript](skills/wechat-channels-transcript/SKILL.md) — `npx skills add onefeedapi/skills --skill wechat-channels-transcript`
- [RedNote note search](skills/rednote-note-research/SKILL.md) — `npx skills add onefeedapi/skills --skill rednote-note-research`
- [Xingtu rate cards](skills/xingtu-rate-card/SKILL.md) — `npx skills add onefeedapi/skills --skill xingtu-rate-card`
- [Pugongying cost trend](skills/pgy-cost-trend/SKILL.md) — `npx skills add onefeedapi/skills --skill pgy-cost-trend`


[Skills directory](https://skills.sh/onefeedapi/skills) · Run `npx skills add onefeedapi/skills --list` in your project to browse without installing. Review the instructions before choosing one skill.

[视频号逐字稿剪辑单 · Check cut points offline](skills/channels-cut-sheet/SKILL.md) · `npx skills add onefeedapi/skills --skill channels-cut-sheet`

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

[四个离线练习 · Four offline examples](START.md) · [71 个分项安装命令 · All 71 install commands](INSTALL.md) · [编辑工作流 · Creator Desk](https://github.com/onefeedapi/creator-desk)

## Try one skill with saved data

Run one command in your project, then give your assistant the quoted prompt. These examples require no API key.

### [WeChat Channels transcripts](https://github.com/onefeedapi/skills/blob/main/wechat-channels-transcript/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-transcript
```

> Work offline without API calls. Use saved cues in milliseconds. “Heat off” runs from 1250 to 3850 and “Add water” from 4200 to 6400. Keep both boundaries and the gap.

The gap is 350 ms. Keep the two time spans separate.

### [Douyin Xingtu creator quotes](https://github.com/onefeedapi/skills/blob/main/xingtu-rate-card/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-rate-card
```

> Work offline without API calls. My budget is CNY 5,000. Creator A asks for 4,500 plus 800 for usage rights. B asks for 12% of unknown sales. Which deal is definitely within budget?

A exceeds the budget by CNY 300. B needs a sales figure.

### [RedNote Pugongying case review](https://github.com/onefeedapi/skills/blob/main/pgy-case-median/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

> Work offline without API calls. Note views are A 0, B 100, B 100, C 140, D 9600 and E missing. Deduplicate by ID and report mean and median with your missing-value rule.

Keep zero, omit missing E and count B once. Four notes give a mean of 2,460 and a median of 120.

[71 research skills](https://github.com/onefeedapi/skills/blob/main/INSTALL.md) · [5 offline editing skills](https://github.com/onefeedapi/creator-desk)

## Install a single workflow

Choose one skill name below and run the command in your project. Installation does not query social platforms. Use saved data offline or approve a separate budget for a live query.

```sh
npx skills add onefeedapi/skills --skill wechat-article-archive
```

| Workflow | --skill | API |
|---|---|---|
| [Archive WeChat articles to Markdown and CSV](skills/wechat-article-archive/SKILL.md) | `wechat-article-archive` |  [EN](https://onefeedapi.com/apis/wechat_mp/articles/export/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-article-archive) |
| [Measure WeChat article engagement](skills/wechat-article-engagement/SKILL.md) | `wechat-article-engagement` |  [EN](https://onefeedapi.com/apis/wechat_mp/articles/metrics/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-article-engagement) |
| [Identify buying questions in WeChat Channels comments](skills/wechat-channels-buying-questions/SKILL.md) | `wechat-channels-buying-questions` |  [EN](https://onefeedapi.com/apis/wechat_channels/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-channels-buying-questions) |
| [Audit a Douyin account’s posting cadence](skills/douyin-posting-cadence/SKILL.md) | `douyin-posting-cadence` |  [EN](https://onefeedapi.com/apis/douyin/users/videos/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-posting-cadence) |
| [Check Douyin Xingtu audience fit](skills/xingtu-audience-fit/SKILL.md) | `xingtu-audience-fit` |  [EN](https://onefeedapi.com/apis/douyin/xingtu/creators/audience/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-audience-fit) |
| [Review RedNote creator follower growth](skills/pgy-follower-growth/SKILL.md) | `pgy-follower-growth` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/followers/history/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-follower-growth) |
| [Explore RedNote product seeding trends](skills/rednote-seeding-board/SKILL.md) | `rednote-seeding-board` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/notes/trending/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-seeding-board) |
| [Separate Douyin search and content associations](skills/douyin-related-keywords/SKILL.md) | `douyin-related-keywords` |  [EN](https://onefeedapi.com/apis/douyin/index/keywords/related/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-related-keywords) |
| [Extract correction requests from Bilibili comments](skills/bilibili-comment-errata/SKILL.md) | `bilibili-comment-errata` |  [EN](https://onefeedapi.com/apis/bilibili/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=bilibili-comment-errata) |
| [Prioritize YouTube subtitle requests](skills/youtube-comment-localization/SKILL.md) | `youtube-comment-localization` |  [EN](https://onefeedapi.com/apis/youtube/videos/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=youtube-comment-localization) |
| [Find spikes in the WeChat Index](skills/wechat-index-spikes/SKILL.md) | `wechat-index-spikes` |  [EN](https://onefeedapi.com/apis/wechat/index/keywords/history/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-index-spikes) |
| [Compare RedNote search trends with publishing activity](skills/pgy-demand-trend/SKILL.md) | `pgy-demand-trend` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/keywords/history/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-demand-trend) |
| [Map RedNote searches before and after a product query](skills/pgy-search-journey/SKILL.md) | `pgy-search-journey` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/keywords/related/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-search-journey) |
| [Build a shortlist of similar RedNote creators](skills/pgy-creator-alternatives/SKILL.md) | `pgy-creator-alternatives` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/related/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=pgy-creator-alternatives) |
| [Compare RedNote product complaints by variant](skills/rednote-review-variants/SKILL.md) | `rednote-review-variants` |  [EN](https://onefeedapi.com/apis/xiaohongshu/shop/products/reviews/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-review-variants) |
| [Extract text from RedNote note images in order](skills/rednote-image-ocr/SKILL.md) | `rednote-image-ocr` |  [EN](https://onefeedapi.com/apis/xiaohongshu/notes/text/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-image-ocr) |
| [Audit pinned RedNote posts against recent notes](skills/rednote-pinned-audit/SKILL.md) | `rednote-pinned-audit` |  [EN](https://onefeedapi.com/apis/xiaohongshu/users/notes/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=rednote-pinned-audit) |
| [Compare Douyin Xingtu collaboration rate cards](skills/xingtu-rate-card/SKILL.md) | `xingtu-rate-card` |  [EN](https://onefeedapi.com/apis/douyin/xingtu/creators/rates/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-rate-card) |
| [Interpret Xingtu commerce performance ranges](skills/xingtu-commerce-report/SKILL.md) | `xingtu-commerce-report` |  [EN](https://onefeedapi.com/apis/douyin/xingtu/creators/conversion/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-commerce-report) |
| [Assess completion of a sponsored Douyin video](skills/xingtu-completion-audit/SKILL.md) | `xingtu-completion-audit` |  [EN](https://onefeedapi.com/apis/douyin/xingtu/videos/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=xingtu-completion-audit) |
| [Interpret Douyin keyword audience affinity](skills/douyin-keyword-tgi/SKILL.md) | `douyin-keyword-tgi` |  [EN](https://onefeedapi.com/apis/douyin/index/keywords/audience/get/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-keyword-tgi) |
| [Reconcile bulk Douyin video metrics](skills/douyin-batch-metrics/SKILL.md) | `douyin-batch-metrics` |  [EN](https://onefeedapi.com/apis/douyin/videos/metrics/batch/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-batch-metrics) |
| [Check which Douyin creators are currently live](skills/douyin-live-check/SKILL.md) | `douyin-live-check` |  [EN](https://onefeedapi.com/apis/douyin/lives/search/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=douyin-live-check) |
| [Analyze recent trending WeChat articles](skills/wechat-trending-brief/SKILL.md) | `wechat-trending-brief` |  [EN](https://onefeedapi.com/apis/wechat_mp/articles/trending/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-trending-brief) |
| [Extract follow-up questions from curated WeChat comments](skills/wechat-editorial-questions/SKILL.md) | `wechat-editorial-questions` |  [EN](https://onefeedapi.com/apis/wechat_mp/articles/comments/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-editorial-questions) |
| [Review a WeChat Channels replay schedule](skills/wechat-replay-schedule/SKILL.md) | `wechat-replay-schedule` |  [EN](https://onefeedapi.com/apis/wechat_channels/users/live_replays/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-replay-schedule) |
| [Build a WeChat Channels series index](skills/wechat-series-index/SKILL.md) | `wechat-series-index` |  [EN](https://onefeedapi.com/apis/wechat_channels/collections/videos/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-series-index) |
| [Compare WeChat Channels engagement snapshots](skills/wechat-channels-snapshot/SKILL.md) | `wechat-channels-snapshot` |  [EN](https://onefeedapi.com/apis/wechat_channels/videos/metrics/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=wechat-channels-snapshot) |
| [Distinguish Weibo repost commentary from quoted text](skills/weibo-repost-context/SKILL.md) | `weibo-repost-context` |  [EN](https://onefeedapi.com/apis/weibo/posts/reposts/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=weibo-repost-context) |
| [Compare saves and coins across trending Bilibili videos](skills/bilibili-save-signals/SKILL.md) | `bilibili-save-signals` |  [EN](https://onefeedapi.com/apis/bilibili/videos/trending/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=bilibili-save-signals) |
| [Audit formats in YouTube community posts](skills/youtube-community-poll/SKILL.md) | `youtube-community-poll` |  [EN](https://onefeedapi.com/apis/youtube/channels/posts/list/?utm_source=github&utm_medium=readme&utm_campaign=skills&utm_content=youtube-community-poll) |

More workflows

- [`wechat-channels-transcript`](skills/wechat-channels-transcript/SKILL.md)
- [`xingtu-content-fit`](skills/xingtu-content-fit/SKILL.md)
- [`pgy-cost-trend`](skills/pgy-cost-trend/SKILL.md)
- [`douyin-keyword-index`](skills/douyin-keyword-index/SKILL.md)
- [`bilibili-danmaku-review`](skills/bilibili-danmaku-review/SKILL.md)

Start with one note. Ask for the sample count and unmatched comments before choosing questions to answer. When comparing two groups, keep the time window and page limit per note the same.

## Try the example and check the result

Open the [comment analysis skill](skills/comment-themes/SKILL.md) and check parameters in an MCP-enabled client first.
> Describe xiaohongshu.notes.comments.list and its price. List the required inputs and stop before fetching live records.

Catalog excerpt for identifying the operation. Read the current quote before running it.
```json
{
  "id": "xiaohongshu.notes.comments.list",
  "path": "/v1/xiaohongshu/notes/comments/list",
  "method": "GET"
}
```

## Endpoint reference

- [Douyin trend-index keyword trends · douyin-keyword-index](https://onefeedapi.com/apis/douyin/index/keywords/history/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Douyin hot search board · douyin-trend-brief](https://onefeedapi.com/apis/douyin/trends/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Douyin video comments · douyin-comment-faq](https://onefeedapi.com/apis/douyin/videos/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Douyin video detail · douyin-video-review](https://onefeedapi.com/apis/douyin/videos/get/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Douyin video search · competitor-monitor](https://onefeedapi.com/apis/douyin/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Douyin Xingtu creator content mix · xingtu-content-fit](https://onefeedapi.com/apis/douyin/xingtu/creators/content_mix/get/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Douyin Xingtu creator search · creator-shortlist](https://onefeedapi.com/apis/douyin/xingtu/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [WeChat Channels video search · wechat-channels-scan](https://onefeedapi.com/apis/wechat_channels/videos/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [WeChat Channels video transcript · wechat-channels-transcript](https://onefeedapi.com/apis/wechat_channels/videos/transcript/get/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [WeChat Official Account articles · wechat-brief](https://onefeedapi.com/apis/wechat_mp/accounts/articles/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [WeChat Official Account name search · wechat-account-finder](https://onefeedapi.com/apis/wechat_mp/accounts/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Xiaohongshu note comments · comment-themes](https://onefeedapi.com/apis/xiaohongshu/notes/comments/list/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Xiaohongshu note search · competitor-monitor, rednote-note-research](https://onefeedapi.com/apis/xiaohongshu/notes/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Xiaohongshu PGY creator core figures history · pgy-cost-trend](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/costs/history/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)
- [Xiaohongshu PGY creator search · rednote-creator-budget](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/search/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=reference_en)

Use only public data you are authorized to process. Sample records are fictional. Live calls may incur charges. Review the price and set a budget before requesting another page.

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_en&capability=wechat.posts.search) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_en)

## 10 focused investigations

- [Trace coverage of an event in WeChat articles](skills/wechat-coverage-ledger/SKILL.md) · `npx skills add onefeedapi/skills --skill wechat-coverage-ledger`
- [Check a quotation against a public WeChat article](skills/wechat-claim-check/SKILL.md) · `npx skills add onefeedapi/skills --skill wechat-claim-check`
- [Extract reader corrections from featured WeChat comments](skills/wechat-reader-corrections/SKILL.md) · `npx skills add onefeedapi/skills --skill wechat-reader-corrections`
- [Find unanswered follow-ups in WeChat Channels threads](skills/channels-answer-gaps/SKILL.md) · `npx skills add onefeedapi/skills --skill channels-answer-gaps`
- [Reconstruct a Douyin support thread without counting duplicate replies](skills/douyin-support-thread/SKILL.md) · `npx skills add onefeedapi/skills --skill douyin-support-thread`
- [Turn Bilibili replies into a version compatibility checklist](skills/bilibili-version-notes/SKILL.md) · `npx skills add onefeedapi/skills --skill bilibili-version-notes`
- [Check a Douyin creator archive for skipped episode numbers](skills/douyin-series-gaps/SKILL.md) · `npx skills add onefeedapi/skills --skill douyin-series-gaps`
- [Compare a Douyin Xingtu brief with recent creator vocabulary](skills/xingtu-brief-vocabulary/SKILL.md) · `npx skills add onefeedapi/skills --skill xingtu-brief-vocabulary`
- [Estimate typical performance of comparable Pugongying note cases](skills/pgy-case-median/SKILL.md) · `npx skills add onefeedapi/skills --skill pgy-case-median`
- [Compare RedNote and Douyin autocomplete intent for the same seed](skills/rednote-douyin-intent/SKILL.md) · `npx skills add onefeedapi/skills --skill rednote-douyin-intent`

The skills and documentation in this repository use the [MIT License](LICENSE). API access and returned data have separate terms.
