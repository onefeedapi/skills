# Which skill should I try? · 用一份样本选技能

Install only the skill you need from a project directory. Paste the matching exercise into your agent. All examples here are fictional. No API key, live search or account is needed for these exercises.

在项目目录只安装需要的一项。把练习发给助手时保留“仅使用样本”限制。以下数字、标题和账号均为虚构，不代表任何真实查询。

## How many publishers covered the event? · 公众号报道去重

```sh
npx skills add onefeedapi/skills --skill wechat-coverage-ledger
```

| Publisher | Title | Link ID |
|---|---|---|
| A | 咖啡节地图 | p1 |
| A | 咖啡节地图 | p1 |
| B | 咖啡节地图 | p2 |
| C | 周日交通提醒 | p3 |

仅使用表中样本，不联网。整理咖啡节的报道清单，指出谁可能是转载方、哪些事实还缺证据。

Three distinct links remain. Compare p1 and p2 before counting independent reports. The title of p3 alone does not establish relevance. Without dates, do not infer who published first.

[Skill](skills/wechat-coverage-ledger/SKILL.md) · [Search parameters](https://onefeedapi.com/apis/wechat/posts/search/) · [Optional Apify search](https://apify.com/onefeedapi/wechat-official-account-articles)

## Does one viral post distort the benchmark? · 蒲公英案例中位数

```sh
npx skills add onefeedapi/skills --skill pgy-case-median
```

仅使用样本，不联网。同一达人、同一形式、同一统计窗口，笔记编号和阅读量分别为 A=0、B=100、B=100、C=200、D=9700、E=未知。典型表现是多少？

Keep the zero, count B once and exclude E. Four observations remain. The median is 150 reads, the mean is 2,500 and the mean without D is 100. Report the three numbers together before choosing a benchmark.

[Skill](skills/pgy-case-median/SKILL.md)

## Can this creator meet the audience brief? · 星图人群匹配

```sh
npx skills add onefeedapi/skills --skill xingtu-audience-fit
```

仅使用样本，不联网。要求至少 30% 的粉丝同时为 18–24 岁且在广东。年龄占比为 48%，广东占比为 37%，是否达标？

The overlap could range from 0% to 37%. Neither the two percentages nor their product can establish a match. Request a cross-tabulation before shortlisting.

[Skill](skills/xingtu-audience-fit/SKILL.md)

## Where should I cut a clip? · 视频号逐字稿定位

```sh
npx skills add onefeedapi/skills --skill wechat-channels-transcript
```

仅整理已有样本，不要提交转写。00:00–00:07 介绍路线，00:07–00:14 “从东门进场”，00:16–00:20 “雨天改走北门”。标记剪辑时不能省略的条件。

Keep both instructions. The 14–16 second gap is unverified. Flag it for review before quoting the clip as a continuous statement.

[Skill](skills/wechat-channels-transcript/SKILL.md) · [All commands · 完整安装清单](INSTALL.md)
