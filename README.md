# OneFeedAPI Skills

[MCP setup](https://onefeedapi.com/mcp/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [中文配置](https://onefeedapi.com/zh/mcp/?utm_source=github&utm_medium=referral&utm_campaign=skills)

Try this first: “Find the Xiaohongshu note search operation and explain its parameters. Stop before calling it.” This checks discovery without spending credits.

## Claude Code · 安装二十九个技能

Run these commands in Claude Code to add the OneFeedAPI community marketplace and install all 29 workflows. Connect [OneFeedAPI MCP](https://onefeedapi.com/mcp/) separately before using the tools.

在 Claude Code 中依次执行以下命令。插件只安装二十九个技能，使用前请另行[连接 MCP](https://onefeedapi.com/zh/mcp/)。

```text
/plugin marketplace add onefeedapi/skills
/plugin install onefeedapi@onefeedapi
/reload-plugins
```

Try `/onefeedapi:competitor-monitor` with the prompt below to preview a comparison without making paid queries.

> 对比比亚迪和特斯拉在抖音的讨论。只用 find 和 describe 列出查询计划和费用上限，停下来等我确认。

## Install in Cursor · 安装到当前项目

From your project directory, preview the 29 skills and install the competitor monitor. Review the instructions before enabling it.

```sh
npx skills add onefeedapi/skills --list
npx skills add onefeedapi/skills --skill competitor-monitor -a cursor --copy
```

也可[下载竞品监测 ZIP](https://github.com/onefeedapi/skills/releases/download/competitor-monitor-v1.0.0/onefeedapi-competitor-monitor.zip)。压缩包只包含 SKILL.md，适合支持手动导入的客户端。安装后先连接 OneFeedAPI MCP，再试用下面的指令。

> 对比两家新能源汽车品牌在抖音和小红书上的公开讨论。只用 find 和 describe 列出查询关键词、请求次数和最高费用，等我确认后再查。

The preview should propose at most four first-page queries for two brands on two platforms. Check the quoted USD limit for each query. Never share your API key in chat.

## Available workflows · 可选任务

29 research workflows for MCP-enabled assistants. Configure https://onefeedapi.com/mcp first. Copy a selected directory into your client's skills directory or use its SKILL.md as a manual workflow. Review permissions and spending caps before use.

- [视频号转文字与时间戳](wechat-channels-transcript/SKILL.md) · Turn a public WeChat Channels link into a timestamped transcript or resume an existing job.
- [抖音星图达人内容匹配](xingtu-content-fit/SKILL.md) · Evaluate a Douyin Xingtu creator’s topic mix against a campaign brief before committing spend.
- [小红书蒲公英成本趋势](pgy-cost-trend/SKILL.md) · Check whether creator collaboration costs changed across comparable RedNote Pugongying periods.
- [抖音巨量算数关键词趋势](douyin-keyword-index/SKILL.md) · Compare the search and composite indices of Douyin keywords over a fixed date range.
- [B站弹幕反馈复盘](bilibili-danmaku-review/SKILL.md) · Review a Bilibili video’s public danmaku for recurring questions and confusing sections.

- [Build a Douyin creator shortlist](creator-shortlist/SKILL.md)
- [Compare brand mentions across platforms](competitor-monitor/SKILL.md)
- [Summarize recent WeChat articles](wechat-brief/SKILL.md)
- [Analyze Xiaohongshu comment themes](comment-themes/SKILL.md)

- [小红书选题 · Research Xiaohongshu notes by topic](rednote-note-research/SKILL.md)
- [小红书达人预算 · Compare Xiaohongshu creator quotes against a campaign budget](rednote-creator-budget/SKILL.md)
- [抖音热点简报 · Turn a Douyin trend board into an editorial brief](douyin-trend-brief/SKILL.md)
- [抖音视频复盘 · Review engagement on one public Douyin video](douyin-video-review/SKILL.md)
- [视频号内容调研 · Find relevant WeChat Channels videos for a topic](wechat-channels-scan/SKILL.md)
- [TikTok 内容形式分析 · Compare TikTok video formats for a keyword](tiktok-format-scan/SKILL.md)
- [X 品牌舆情 · Review recent public X posts mentioning a brand](x-mentions-brief/SKILL.md)
- [B站教程路线 · Map Bilibili tutorials to a learning path](bilibili-tutorial-map/SKILL.md)

- [YouTube 频道筛选 · Find YouTube channels for a research topic](youtube-channel-discovery/SKILL.md)
- [Reddit 用户痛点 · Map user problems in public Reddit discussions](reddit-problem-map/SKILL.md)
- [知乎问题调研 · Discover questions and content gaps on Zhihu](zhihu-question-discovery/SKILL.md)
- [微博事件时间线 · Build a timeline of public Weibo mentions](weibo-event-timeline/SKILL.md)
- [快手视频标题分析 · Compare Kuaishou title hooks by topic](kuaishou-video-hooks/SKILL.md)
- [抖音评论 FAQ · Turn public Douyin video comments into a product FAQ](douyin-comment-faq/SKILL.md)
- [Instagram 评论分拣 · Triage Instagram post comments into support queues](instagram-feedback-triage/SKILL.md)
- [LinkedIn 行业观察 · Compare LinkedIn industry announcements](linkedin-topic-brief/SKILL.md)
- [Pinterest 灵感板 · Organize Pinterest pins into a design reference board](pinterest-moodboard/SKILL.md)
- [Threads 讨论脉络 · Group public Threads posts by viewpoint](threads-conversation-map/SKILL.md)
- [TikTok Shop 商品比价 · Compare TikTok Shop listing prices for one product](tiktok-product-scan/SKILL.md)
- [公众号同名账号核对 · Disambiguate WeChat Official Accounts by name](wechat-account-finder/SKILL.md)

中文示例：请帮我找做新能源汽车测评的达人。先列出查询方式和单页费用，等我确认后再查询。

Each workflow requires a budget check. Discovery is free. Live data queries may incur fees even for empty responses or some errors.

[Docs](https://onefeedapi.com/docs/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [中文文档](https://onefeedapi.com/zh/docs/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=skills)

Contact: support@onefeedapi.com

**[选题调研还是用户反馈](https://onefeedapi.com/zh/integrations/workbuddy/?utm_source=github&utm_medium=referral&utm_campaign=skills&utm_content=field_note)**

不知道该写什么时用 rednote-note-research 找主题。有具体抖音视频时用 douyin-comment-faq 整理用户提问。

Start with a topic for RedNote research or a video ID for a Douyin FAQ.
