# Social research skills for Claude Code and RedNote comment analysis

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

## Install a single workflow

Choose one skill name below and run the command in your project. Installation does not query social platforms. Use saved data offline or approve a separate budget for a live query.

```sh
npx skills add onefeedapi/skills --skill wechat-article-archive
```

| Workflow | --skill | API |
|---|---|---|
| [Archive WeChat articles to Markdown and CSV](wechat-article-archive/SKILL.md) | `wechat-article-archive` |  [EN](https://onefeedapi.com/apis/wechat_mp/articles/export/) |
| [Measure WeChat article engagement](wechat-article-engagement/SKILL.md) | `wechat-article-engagement` |  [EN](https://onefeedapi.com/apis/wechat_mp/articles/metrics/) |
| [Identify buying questions in WeChat Channels comments](wechat-channels-buying-questions/SKILL.md) | `wechat-channels-buying-questions` |  [EN](https://onefeedapi.com/apis/wechat_channels/videos/comments/list/) |
| [Audit a Douyin account’s posting cadence](douyin-posting-cadence/SKILL.md) | `douyin-posting-cadence` |  [EN](https://onefeedapi.com/apis/douyin/users/videos/list/) |
| [Check Douyin Xingtu audience fit](xingtu-audience-fit/SKILL.md) | `xingtu-audience-fit` |  [EN](https://onefeedapi.com/apis/douyin/xingtu/creators/audience/get/) |
| [Review RedNote creator follower growth](pgy-follower-growth/SKILL.md) | `pgy-follower-growth` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/followers/history/) |
| [Explore RedNote product seeding trends](rednote-seeding-board/SKILL.md) | `rednote-seeding-board` |  [EN](https://onefeedapi.com/apis/xiaohongshu/pgy/notes/trending/) |
| [Separate Douyin search and content associations](douyin-related-keywords/SKILL.md) | `douyin-related-keywords` |  [EN](https://onefeedapi.com/apis/douyin/index/keywords/related/) |
| [Extract correction requests from Bilibili comments](bilibili-comment-errata/SKILL.md) | `bilibili-comment-errata` |  [EN](https://onefeedapi.com/apis/bilibili/videos/comments/list/) |
| [Prioritize YouTube subtitle requests](youtube-comment-localization/SKILL.md) | `youtube-comment-localization` |  [EN](https://onefeedapi.com/apis/youtube/videos/comments/list/) |
| [Find spikes in the WeChat Index](wechat-index-spikes/SKILL.md) | `wechat-index-spikes` |  [EN](https://onefeedapi.com/apis/wechat/index/keywords/history/) |

More workflows

- [`wechat-channels-transcript`](wechat-channels-transcript/SKILL.md)
- [`xingtu-content-fit`](xingtu-content-fit/SKILL.md)
- [`pgy-cost-trend`](pgy-cost-trend/SKILL.md)
- [`douyin-keyword-index`](douyin-keyword-index/SKILL.md)
- [`bilibili-danmaku-review`](bilibili-danmaku-review/SKILL.md)

Start with one note. Ask for the sample count and unmatched comments before choosing questions to answer. When comparing two groups, keep the time window and page limit per note the same.

## Try the example and check the result

Open the [comment analysis skill](comment-themes/SKILL.md) and check parameters in an MCP-enabled client first.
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

[Sign up for trial credit](https://onefeedapi.com/en/console/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_en) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_en)
