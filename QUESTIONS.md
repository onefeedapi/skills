# Choose by question · 从问题选技能

Open a question to review its instructions and copy one command for your project. Installation does not run a live lookup. Before using live data, ask for a price preview and approve a budget.

点开问题可查看技能原文并复制安装命令。安装不会查询实时数据。实时查询前先预览费用并确认预算。

**Offline example · 离线试用**

For the first skill, paste this prompt after installing.

> 只处理以下样本，不联网。片段 A 为 1–4 秒，B 为 3.5–6.2 秒，C 为 9–11 秒。合并重叠区间后，8 秒的剪辑还剩多少时间？

Expected result · 预期结果　A+B = 5.2 s, C = 2 s, 0.8 s left.

[Full catalog · 完整目录](INSTALL.md)

## WeChat Channels · 视频号

<details>
<summary>Which transcript cuts overlap? · 剪辑片段是否重叠？</summary>

Compare the union of intervals with the edit budget.

[Review skill · 查看技能](skills/channels-cut-sheet/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill channels-cut-sheet
```

</details>

<details>
<summary>When did broadcasts with replays start? · 有回放的直播通常几点开播？</summary>

Keep replay dates separate from broadcast dates.

[Review skill · 查看技能](skills/wechat-replay-schedule/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-replay-schedule
```

</details>

<details>
<summary>Which follow-ups still need an answer? · 哪些追问还没人答？</summary>

Check replies in context before marking a case closed.

[Review skill · 查看技能](skills/channels-answer-gaps/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill channels-answer-gaps
```

</details>

<details>
<summary>What stops viewers from ordering? · 观众下单前在问什么？</summary>

Separate size and availability questions from returns.

[Review skill · 查看技能](skills/wechat-channels-buying-questions/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-buying-questions
```

</details>

<details>
<summary>What changed since yesterday? · 昨天到今天增加了多少互动？</summary>

Use two snapshots of the same video and flag falling counters.

[Review skill · 查看技能](skills/wechat-channels-snapshot/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-channels-snapshot
```

</details>


## Douyin Xingtu · 星图

<details>
<summary>Does the audience match our brief? · 受众符合目标人群吗？</summary>

Keep unknown demographics visible.

[Review skill · 查看技能](skills/xingtu-audience-fit/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-audience-fit
```

</details>

<details>
<summary>Is the creator already covering this niche? · 达人平时做这个题材吗？</summary>

Compare the topic mix with the brief before asking for a quote.

[Review skill · 查看技能](skills/xingtu-content-fit/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-content-fit
```

</details>

<details>
<summary>Which words would sound natural in the brief? · 脚本里哪些词更符合达人习惯？</summary>

Use terms from recent work without inventing endorsements.

[Review skill · 查看技能](skills/xingtu-brief-vocabulary/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-brief-vocabulary
```

</details>

<details>
<summary>Did viewers finish the sponsored clip? · 商单视频的完播表现如何？</summary>

Compare like durations and identify the observation window.

[Review skill · 查看技能](skills/xingtu-completion-audit/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-completion-audit
```

</details>

<details>
<summary>How precise is the sales estimate? · 带货表现能精确到什么程度？</summary>

Report ranges and keep their endpoints intact.

[Review skill · 查看技能](skills/xingtu-commerce-report/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-commerce-report
```

</details>


## RedNote · 小红书

<details>
<summary>What is a typical sponsored result? · 同类商单的中位数是多少？</summary>

Show sample size alongside the median.

[Review skill · 查看技能](skills/pgy-case-median/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

</details>

<details>
<summary>Who else fits a similar brief? · 哪些达人可以替补？</summary>

Explain the comparison criteria for each candidate.

[Review skill · 查看技能](skills/pgy-creator-alternatives/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-creator-alternatives
```

</details>

<details>
<summary>Is follower growth sustained? · 涨粉是持续的还是单日突增？</summary>

Check changes across comparable dates.

[Review skill · 查看技能](skills/pgy-follower-growth/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-follower-growth
```

</details>

<details>
<summary>Is demand growing faster than content supply? · 搜索需求增长快于内容供给吗？</summary>

Compare growth rates over the same period.

[Review skill · 查看技能](skills/pgy-demand-trend/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-demand-trend
```

</details>

<details>
<summary>What do shoppers search for next? · 用户下一步搜什么？</summary>

Keep related terms separate from observed follow-up searches.

[Review skill · 查看技能](skills/pgy-search-journey/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-search-journey
```

</details>

<details>
<summary>Does a query mean the same thing on both platforms? · 同一关键词在两端意图一样吗？</summary>

Compare the questions asked on each platform.

[Review skill · 查看技能](skills/rednote-douyin-intent/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill rednote-douyin-intent
```

</details>

<details>
<summary>Which size draws complaints? · 偏小的评价集中在哪个尺码？</summary>

Keep unlabelled variants in a separate bucket.

[Review skill · 查看技能](skills/rednote-review-variants/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill rednote-review-variants
```

</details>

<details>
<summary>Do pinned notes still reflect current work? · 置顶笔记还代表近期内容吗？</summary>

Compare pinned examples with the recent feed.

[Review skill · 查看技能](skills/rednote-pinned-audit/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill rednote-pinned-audit
```

</details>


## Douyin · 抖音

<details>
<summary>Which audience is overrepresented? · 哪些人群对该词偏好更强？</summary>

Use the stated baseline. TGI does not give audience size.

[Review skill · 查看技能](skills/douyin-keyword-tgi/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill douyin-keyword-tgi
```

</details>

<details>
<summary>Are any episodes missing from the list? · 作品合集是否缺集？</summary>

Mark gaps for review without assuming deletion.

[Review skill · 查看技能](skills/douyin-series-gaps/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill douyin-series-gaps
```

</details>

<details>
<summary>Who is live right now? · 哪些账号正在直播？</summary>

Record the observation time before sharing the shortlist.

[Review skill · 查看技能](skills/douyin-live-check/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill douyin-live-check
```

</details>


## WeChat articles · 公众号

<details>
<summary>How many sources covered an event? · 同一事件有多少来源报道？</summary>

Deduplicate links before comparing headlines.

[Review skill · 查看技能](skills/wechat-coverage-ledger/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-coverage-ledger
```

</details>

<details>
<summary>Which reader questions merit a follow-up? · 哪些留言值得写下一篇？</summary>

Group recurring questions and preserve a short example.

[Review skill · 查看技能](skills/wechat-editorial-questions/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-editorial-questions
```

</details>

<details>
<summary>Which details need fact checking? · 读者指出了哪些疑似错误？</summary>

Pair each proposed correction with the original claim.

[Review skill · 查看技能](skills/wechat-reader-corrections/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-reader-corrections
```

</details>

<details>
<summary>When did interest jump? · 微信指数哪天出现异常？</summary>

Flag the date and baseline without assuming a cause.

[Review skill · 查看技能](skills/wechat-index-spikes/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-index-spikes
```

</details>

<details>
<summary>Which recent stories should the desk review? · 近期热文里哪些值得复盘？</summary>

Group overlapping stories and name the coverage window.

[Review skill · 查看技能](skills/wechat-trending-brief/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill wechat-trending-brief
```

</details>


## Tutorials · B站与 YouTube

<details>
<summary>Which versions still work? · 教程适用于哪些版本？</summary>

Separate confirmed setups from unverified suggestions.

[Review skill · 查看技能](skills/bilibili-version-notes/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill bilibili-version-notes
```

</details>

<details>
<summary>Which step needs correction? · 评论指出教程哪一步有误？</summary>

Map each correction to the relevant step.

[Review skill · 查看技能](skills/bilibili-comment-errata/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill bilibili-comment-errata
```

</details>

<details>
<summary>Where do viewers get stuck? · 观众在哪个时间点卡住？</summary>

Cluster nearby timestamps and inspect the surrounding explanation.

[Review skill · 查看技能](skills/bilibili-danmaku-review/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill bilibili-danmaku-review
```

</details>

<details>
<summary>Which community posts were polls? · 社区帖子里哪些是投票？</summary>

Separate polls from ordinary posts before comparing formats.

[Review skill · 查看技能](skills/youtube-community-poll/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill youtube-community-poll
```

</details>
