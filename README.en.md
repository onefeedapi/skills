# Social research skills for Claude Code and RedNote comment analysis

[简体中文](README.zh-CN.md) · [OneFeedAPI](README.md)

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
