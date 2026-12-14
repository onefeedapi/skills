# OneFeedAPI Skills

[MCP setup](https://onefeedapi.com/mcp/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [中文配置](https://onefeedapi.com/zh/mcp/?utm_source=github&utm_medium=referral&utm_campaign=skills)

Try this first: “Find the Xiaohongshu note search operation and explain its parameters. Stop before calling it.” This checks discovery without spending credits.

## Claude Code · 安装四个技能

Run these commands in Claude Code to add the OneFeedAPI community marketplace and install all four workflows. Connect [OneFeedAPI MCP](https://onefeedapi.com/mcp/) separately before using the tools.

在 Claude Code 中依次执行以下命令。插件只安装四个技能，使用前请另行[连接 MCP](https://onefeedapi.com/zh/mcp/)。

```text
/plugin marketplace add onefeedapi/skills
/plugin install onefeedapi@onefeedapi
/reload-plugins
```

Try `/onefeedapi:competitor-monitor` with the prompt below to preview a comparison without making paid queries.

> 对比比亚迪和特斯拉在抖音的讨论。只用 find 和 describe 列出查询计划和费用上限，停下来等我确认。

## Install in Cursor · 安装到当前项目

From your project directory, preview the four skills and install the competitor monitor. Review the instructions before enabling it.

```sh
npx skills add onefeedapi/skills --list
npx skills add onefeedapi/skills --skill competitor-monitor -a cursor --copy
```

也可[下载竞品监测 ZIP](https://github.com/onefeedapi/skills/releases/download/competitor-monitor-v1.0.0/onefeedapi-competitor-monitor.zip)。压缩包只包含 SKILL.md，适合支持手动导入的客户端。安装后先连接 OneFeedAPI MCP，再试用下面的指令。

> 对比两家新能源汽车品牌在抖音和小红书上的公开讨论。只用 find 和 describe 列出查询关键词、请求次数和最高费用，等我确认后再查。

The preview should propose at most four first-page queries for two brands on two platforms. Check the quoted USD limit for each query. Never share your API key in chat.

## Available workflows · 可选任务

Four research workflows for MCP-enabled assistants. Configure https://onefeedapi.com/mcp first. Copy a selected directory into your client's skills directory or use its SKILL.md as a manual workflow. Review permissions and spending caps before use.

- [Build a Douyin creator shortlist](creator-shortlist/SKILL.md)
- [Compare brand mentions across platforms](competitor-monitor/SKILL.md)
- [Summarize recent WeChat articles](wechat-brief/SKILL.md)
- [Analyze Xiaohongshu comment themes](comment-themes/SKILL.md)

中文示例：请帮我找做新能源汽车测评的达人。先列出查询方式和单页费用，等我确认后再查询。

Each workflow requires a budget check. Discovery is free. Live data queries may incur fees even for empty responses or some errors.

[Docs](https://onefeedapi.com/docs/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [中文文档](https://onefeedapi.com/zh/docs/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [Pricing](https://onefeedapi.com/pricing/?utm_source=github&utm_medium=referral&utm_campaign=skills) · [Console](https://onefeedapi.com/console/?utm_source=github&utm_medium=referral&utm_campaign=skills)

Contact: support@onefeedapi.com
