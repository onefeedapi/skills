# Choose a single skill · 只安装需要的技能

From a local clone, run `python3 find_skill.py xingtu` or `python3 find_skill.py 视频号`. This searches descriptions and prints commands without installing anything. Review the linked instructions first. Choose only the agent you actually use in the installer.

From the repository root, run `python3 -I verify_examples.py` to check all three examples without an account or network connection.

### Which quote fits a ¥6,000 budget? · 达人报价

[Review Xingtu rate cards](skills/xingtu-rate-card/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill xingtu-rate-card
```

Try this offline prompt. “Use only these quotes in CNY. A asks 5,800 for a 30-second placement. B asks 4,000 for a photo. C asks 6,500 for a 30-second placement. My budget is 6,000 for a 30-second placement. Explain exclusions. No API calls.” A is eligible. B is a different format. C exceeds the budget.

### Can I cut a clip at 13 seconds? · 视频号剪辑

[Review the cut sheet](skills/channels-cut-sheet/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill channels-cut-sheet
```

“Use only this transcript. 10–15s: ‘We tested two methods.’ 15–21s: ‘Only the second worked.’ Flag a requested cut at 13s.” The cut is inside the first segment. Keep both segments if the result matters. For a new recording use [transcription](skills/wechat-channels-transcript/SKILL.md) separately, with explicit approval.

### Did campaign costs rise? · 蒲公英投放成本

[Review cost trends](skills/pgy-cost-trend/SKILL.md)

```sh
npx skills add onefeedapi/skills --skill pgy-cost-trend
```

“仅使用样本。上周花费 300 元，曝光 10,000。本周花费 450 元，曝光 20,000。分别计算千次曝光成本，不联网。” 总费用增加，千次曝光成本从 30 元降到 22.5 元。不同投放目标不要直接合并。

[Browse all tasks](INSTALL.md). For the full Codex plugin the manifest points at the repository root, where each skill has its own directory. An MCP connection is optional for saved inputs. Installing does not grant a data budget.

The weekly spend rose from CNY 300 to 450 while impressions doubled from 10,000 to 20,000. The cost per thousand fell from CNY 30 to 22.50. Compare campaigns with the same objective before interpreting the change.

Optional live references · [Xingtu creator rates](https://onefeedapi.com/apis/douyin/xingtu/creators/rates/get/) · [WeChat Channels transcription](https://onefeedapi.com/apis/wechat_channels/videos/transcript/get/) · [Pugongying cost history](https://onefeedapi.com/apis/xiaohongshu/pgy/creators/costs/history/). Live calls require separate authorization and may cost credits.
