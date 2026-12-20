# Claude Code 社媒研究技能与小红书评论分析

[English](README.en.md) · [OneFeedAPI](README.md)

## 按需安装单个技能

在项目目录选择下表中的一个技能名。安装不会发起数据查询。使用已有数据可离线分析，实时查询须另行确认费用。

```sh
npx skills add onefeedapi/skills --skill wechat-article-archive
```

| 任务 | --skill | 接口 |
|---|---|---|
| [公众号文章批量导出 Markdown 和 CSV](wechat-article-archive/SKILL.md) | `wechat-article-archive` | [中文](https://onefeedapi.com/zh/apis/wechat_mp/articles/export/) |
| [公众号文章阅读与分享表现](wechat-article-engagement/SKILL.md) | `wechat-article-engagement` | [中文](https://onefeedapi.com/zh/apis/wechat_mp/articles/metrics/) |
| [视频号评论购买咨询分类](wechat-channels-buying-questions/SKILL.md) | `wechat-channels-buying-questions` | [中文](https://onefeedapi.com/zh/apis/wechat_channels/videos/comments/list/) |
| [抖音账号作品清单与发布频率](douyin-posting-cadence/SKILL.md) | `douyin-posting-cadence` | [中文](https://onefeedapi.com/zh/apis/douyin/users/videos/list/) |
| [抖音星图达人粉丝画像匹配](xingtu-audience-fit/SKILL.md) | `xingtu-audience-fit` | [中文](https://onefeedapi.com/zh/apis/douyin/xingtu/creators/audience/get/) |
| [小红书蒲公英涨粉趋势复盘](pgy-follower-growth/SKILL.md) | `pgy-follower-growth` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/creators/followers/history/) |
| [小红书蒲公英种草热门笔记选题](rednote-seeding-board/SKILL.md) | `rednote-seeding-board` | [中文](https://onefeedapi.com/zh/apis/xiaohongshu/pgy/notes/trending/) |
| [抖音巨量算数关联词选题](douyin-related-keywords/SKILL.md) | `douyin-related-keywords` | [中文](https://onefeedapi.com/zh/apis/douyin/index/keywords/related/) |
| [B站视频评论勘误清单](bilibili-comment-errata/SKILL.md) | `bilibili-comment-errata` | [中文](https://onefeedapi.com/zh/apis/bilibili/videos/comments/list/) |
| [YouTube 评论字幕与语言需求](youtube-comment-localization/SKILL.md) | `youtube-comment-localization` | [中文](https://onefeedapi.com/zh/apis/youtube/videos/comments/list/) |
| [微信指数热点异常日分析](wechat-index-spikes/SKILL.md) | `wechat-index-spikes` | [中文](https://onefeedapi.com/zh/apis/wechat/index/keywords/history/) |

其他常用技能

- [`wechat-channels-transcript`](wechat-channels-transcript/SKILL.md)
- [`xingtu-content-fit`](xingtu-content-fit/SKILL.md)
- [`pgy-cost-trend`](pgy-cost-trend/SKILL.md)
- [`douyin-keyword-index`](douyin-keyword-index/SKILL.md)
- [`bilibili-danmaku-review`](bilibili-danmaku-review/SKILL.md)

评论分析从一篇笔记开始。让助手列出样本数和未能分类的评论，再挑出有证据支持的问题。需要比较两组笔记时，先固定时间范围和每篇取样页数。

## 示例与结果核对

打开[评论分析技能](comment-themes/SKILL.md)，在已配置 MCP 的客户端中先做参数检查。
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

[免费注册并领取试用额度](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_zh) · [查看定价](https://onefeedapi.com/zh/pricing/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=guide_zh)
