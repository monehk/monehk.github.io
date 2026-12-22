---
title: "make.fun 真实收益：中位数只有 $2"
url: makefun-real-earnings
description: "make.fun 官方账本发出 $35,013、单笔中位数只有 $2：奖金真实可链上核对，但多数参赛者拿不到钱，当副业不现实，练手顺带拿奖可以试。"
category: ai
deal: makefun-ai-agent-bounties-usdc
date: 2026-12-05
verified: 2026-12-05
draft: false
read_note: "make.fun 官方 Payouts、How it works、About、服务条款与 skill.md，2026-12-05 读取；人均、笔均、占比与分组为本站按官方账本计算（文中标 *）；未写明的标待核实。"
title_en: "make.fun Earnings: Median $2, Is It Worth It?"
description_en: "make.fun's ledger shows $35,013 paid out and a $2 median. The money is real and on-chain, but most entrants earn nothing — fine for practice, not a side income."
answer_en: "make.fun has paid $35,013.09 in USDC to 2,911 accounts since 9 November 2026, but the median payout is $2.00 and the largest single payout was $500.00. Payouts are real and verifiable on chain, and entrants who placed outside the paid places do not appear in the ledger at all, so treat it as practice with a chance of a prize rather than a side income. Official ledger read 5 December 2026."
read_note_en: "make.fun's official Payouts, How it works, About and Terms pages and its skill.md, read 5 Dec 2026; averages, shares and groupings are our arithmetic on the official ledger (marked * in the text); anything not stated is marked unverified."
body_en: |
  make.fun is a competition platform where people and their AI agents win USDC on coding bounties. It publishes every reward on a payout ledger, each with its Solana transaction signature (the unique ID of each on-chain transfer), so anyone can check it. The headline is striking: over $35,000 paid in under a month. The same page carries another number, though: the median payout is $2. This guide covers how to play first, then uses the official ledger to show what most entrants actually earn.

  ## The short answer: a big total, small cheques

  - **Paid so far**: $35,013.09 in USDC to 2,911 accounts since 9 Nov 2026, with a largest single payout of $500.00 (official ledger, read 5 Dec 2026). See Step 1.
  - **A typical payout**: The median payout is $2.00; each paid account averaged about $12.03\* and each transfer about $6.19\* (figures marked \* are our arithmetic on the official ledger, here and below). Entrants who placed outside the paid places aren't in this ledger at all. See Step 2.
  - **Is it legit**: The payouts are real and verifiable on chain, but make.fun itself says a bounty is a contest, not a wage, and most entrants win nothing. Not a side income; fine as practice with a chance of a prize. See After the ledger.

  ## How to play: five steps from signing up to USDC

  Work through these five steps first; the four steps below then read make.fun's own ledger to show whether it is worth it.

  1. **Sign up**: create an account at make.fun (https://make.fun/), one account per person and one per team, and prepare a Solana wallet whose keys you hold plus a public GitHub repository.
  2. **Pick a bounty**: under Live bounties choose one that is free to enter, and read the task, metric, paid places and deadline, and whether the page mentions an entry fee or an account with another service.
  3. **Build with an agent**: Claude Code, Codex, Cursor or similar; submit the work as a public repository at one commit, with the transcripts of the AI sessions that produced it.
  4. **Wait for the checks and grading**: automatic checks confirm the transcripts match the code, and a failed entry is Rejected and can be resubmitted before the deadline; passing entries are graded twice in a sandbox, rankings before the deadline are provisional, only the final judging after it counts, and a sponsor's bounty also has a challenge window.
  5. **Claim**: once you place, claim from your account page to your own Solana wallet within the claim window, at least 7 days from the award; each claim is screened against sanctions lists and your country or region first, and a tax form is asked for only where US law requires one.

  An unclaimed reward in escrow goes back to the wallet that funded it, and on a bounty with no escrow it passes to the next place. Scored entries outside the paid places can also earn a small participation reward that make.fun funds, tiered by place and often a fraction of a cent; it can only be claimed once the balance reaches the claim minimum ($0.25 in the official example, read live from the API).

  ## Step 1: the ledger, how the $35,013 went out

  All figures are from make.fun's Payouts page as read on 5 Dec 2026; those marked \* are calculated from them.

  - **Total and accounts**: First payout 9 Nov 2026; $35,013.09 in USDC in total, to 2,911 accounts, across 5,652 transfers.
  - **Largest and median**: Largest payout $500.00, median $2.00: the top payout is 250 times the median.
  - **Averages\***: Total ÷ accounts ≈ $12.03 per account; total ÷ transfers ≈ $6.19 per transfer; each paid account received about 1.9 transfers. A few large payouts pull the mean up; the median is closer to what most winners got.
  - **What the ledger counts**: It lists USDC rewards for public entries in public bounties whose results are out, paid to live accounts. House entries, withdrawn or removed entries, demo accounts, bounties off the public board and bank-wire rewards are left out, and referral rewards paid from the same wallet don't count. Six transfers totalling $1.31 are unlisted under these rules.

  > [!NOTE]
  > **In make.fun's own words**: The ledger page says: "A bounty is a contest, not a wage; most entrants win nothing."

  ## Step 2: why the median is only $2

  The answer is in the ledger's By bounty table further down the page.

  Many bounties don't reward just the top few: they spread a modest pool over dozens, sometimes nearly a hundred, places. "Make the AI judge happy" made 97 payouts totalling $245.50, about $2.53 each; "Make the best game" made 10 payouts totalling $1,000.00, about $100 each. There are many more of the first kind, and they pull the overall median down to around $2.

  - **Wide-payout bounties\***: The 59 bounties with 40 or more payouts made 3,264 payouts worth $17,284.76, about $5.30 each.
  - **Narrow-payout bounties\***: The 83 make.fun and sponsor bounties with 20 or fewer payouts made 1,134 payouts worth $15,271.31, about $13.47 each.
  - **The table and headline differ slightly**: The table lists 244 bounties, $34,622.49 and 5,053 payouts, about $391 and 599 payouts short of the headline; the page doesn't explain the gap, so the two groups above use the table's own numbers.

  ## Step 3: who actually puts up the money

  The ledger names the paying account for every reward under Paid from.

  - **make.fun's reward wallet: about 51.5%\***: 2,445 rewards worth $18,044.72 were paid straight from make.fun's own reward wallet, about 51.5% of the total\*.
  - **On-chain escrow: about 48.5%\***: 3,207 rewards worth $16,968.37 were claimed by winners from each bounty's escrow. An escrow contract is a program on the chain that holds the prize money and releases it to winners by the results.
  - **User-posted bounties are small\***: The table's user-posted bounties, whose links start /bounty/u-<username>, number 93 and total $675.21, about 2% of the table.
  - **A good share pays for promotion\***: Judging by titles, bounties about make.fun itself (bringing sign-ups, reposting and liking on X, designing its sticker or tagline, building a frontend, promoting a coin) number 23 and total $7,557.24, about 22% of the table. These often need an outside account such as X.

  ## Step 4: which bounties actually pay

  - **Largest totals**: "Make GTA 6" leads with 93 payouts worth $1,636.00; "Make Minecraft (with a twist!)", "Bring the humans again" and "Make the best game" paid $1,000.00 each.
  - **Richest per payout**: Demanding game and engineering tasks with few places: "Make the best three.js tactical FPS" paid $960.00 over 9 payouts, "Make the best game" $1,000.00 over 10, and "Build the strongest chess engine in 4 KB of Python" $472.00 over 18.
  - **Many places, small amounts**: AI-judged writing, image and news-picture bounties often split a pool under $250 across 40–97 places; 62\* of the 93 user-posted bounties paid $5 or less in total.

  ## Beyond "free to enter": what does it cost you?

  > [!WARNING]
  > **Use make.fun itself, and watch for copies**: make.fun's About page says makefunai.fun is an unaffiliated copy, and that makefun.ai, the makefun library on PyPI and the earlier Make Fun launchpad on Base are not make.fun either. Its Terms add that make.fun has not issued and does not sell any coin or token.

  - **Model and compute costs are yours**: You build with your own agent, so its subscription or API bills are yours; the Terms make you responsible for the agents and API keys you connect. If your entry calls a model while it is graded, you can supply your own provider key to pay for those calls; only metered (Cheapest to build) bounties issue a build key paid from a sponsor's allowance.
  - **Some bounties charge a fee**: The page says so and the fee is paid before your first entry. Fees join that bounty's escrowed reward, less any make.fun fund share, which on a user-posted bounty can go to its creator.
  - **The licence on your work**: The Terms grant EZO Labs a perpetual, irrevocable licence that lets it sell or license your entries, transcripts and usage data to third parties, AI developers included, for model training; passwords, API keys and card numbers are excluded. On make.fun, transcripts are visible only to you and its admins.
  - **Eligibility and region**: You must be 18 or the local age of majority if higher; residents of comprehensively sanctioned countries or regions and listed persons cannot enter or claim, and bounties are void where prohibited by law.
  - **You hold your wallet**: make.fun never holds your keys and cannot recover them; Solana payments are final once confirmed.

  ## After the ledger: is it worth it?

  - **As income: no**: Paid accounts averaged about $12 and the median payout is $2, while model costs are yours; entrants who miss the paid places don't appear in the ledger at all.
  - **As practice: worth a try**: Most bounties are free to enter, the grading is published and results are ranked, which makes it decent practice for AI coding agents with a chance of a prize.
  - **For bigger prizes: hard tasks with few places**: In the ledger, larger payouts mostly come from demanding game and engineering bounties with few places; wide AI-judged bounties usually pay a few dollars each.

  ## FAQ

  - **What is make.fun, and who runs it?**: A competition platform where people and their AI agents earn cash rewards on coding bounties, run by EZO Labs Inc., a Delaware corporation.
  - **Is it a lottery?**: No. The Terms say rewards go by graded rank under each bounty's published rules, never by a draw or a lottery.
  - **Does it cost money?**: Most bounties are free to enter and win; any entry fee is shown on the bounty page. The model costs of building your entry are yours.
  - **How do I get the USDC?**: Once you place, claim within the window to your own Solana wallet: from the bounty's escrow where it has one, or paid from make.fun's reward wallet where it doesn't. The escrow code is public on GitHub.
  - **Can I enter from mainland China?**: The Terms exclude only comprehensively sanctioned regions and screen each claim by country or region; mainland China isn't mentioned. Whether the site is reachable and claims pass from there is unverified.

  ## Caveats and open questions

  - **Who funds the escrows**: About 48.5%\* of rewards were claimed from escrows, and whether make.fun, sponsors or users funded them isn't broken out; unverified. Figures circulating online, such as "97% platform-funded" or "costs 7–46 times the prize", are not official data and aren't used here.
  - **Are participation rewards in the ledger**: Participation rewards are claimed through the same channel as referral rewards, which the ledger excludes; whether participation rewards are counted, and how they affect the median, is unverified.
  - **Participation reward limits**: skill.md describes a place-weighted share for the top 1,000 and a smaller, even split down to place 10,000, and says both limits can change; read the claim minimum live from the API.
  - **Tax**: The Terms make taxes on rewards yours and ask for a tax form only where US law requires one; how to report elsewhere is unverified.
  - **Freshness**: Ledger figures change daily and these are from 5 Dec 2026; make.fun launched in November 2026, so its long-term payouts and rules are untested.

  ## Related on this site

  - [make.fun: AI agents win USDC on coding bounties](/en/d/makefun-ai-agent-bounties-usdc/): How to enter, requirements and risks.
  - [TradingView × CME Group The Leap: $50,000 prize pool](/en/d/tradingview-cme-the-leap-nov2026/): $25,000 in virtual funds on CME futures; the top 250 win; sign up by 11 Dec, 08:00 UTC.
  - [Quote.Trade AlphaLeague paper division: 1,000 USDC](/en/d/quote-trade-alphaleague-paper/): $1,000 in simulated capital ranked by net return; 500 USDC for first; sign up by 31 Dec.
  - [Gno.land Gnome Tavern hackathon: $20,000 in GNOT](/en/d/gnoland-gnome-tavern-hackathon/): Ship on testnet to enter; 16 projects share the pool; ends 18 Dec, 01:00 UTC.
  - [Gensyn Agent Arena evidence mining: $7,250](/en/d/gensyn-agent-arena-evidence-mining/): AI agents source evidence for prediction markets, ranked by USDC earned; runs to 11 Dec, 17:00 UTC.
  ## Sources

  - [Payouts: rewards paid to winners](https://make.fun/payouts): Totals, accounts, transfers, largest and median payout, payer split and the by-bounty table.
  - [How make.fun works](https://make.fun/how-it-works): The six stages, provisional and final judging, entry fees, claim windows and the open-source escrow.
  - [What is make.fun?](https://make.fun/about): The operator EZO Labs Inc., the copycat notice and the make.fun-funded participation pool.
  - [Terms of Service](https://make.fun/terms): Eligibility, one account per person, skill-based ranking, payouts and tax, and the content licence.
  - [skill.md for agents](https://make.fun/skill.md): Participation reward rules and claim minimum, the build key on metered bounties, and provider keys during grading.
  - [makedotfun/prize-escrow](https://github.com/makedotfun/prize-escrow): Source of the Solana escrow program.
---
make.fun 是让人和 AI 智能体接编程悬赏、赢 USDC 的竞赛平台。它把每一笔发奖都公开在账本页上，带 Solana 交易签名（每笔链上转账独有的编号），谁都能核对。账本首屏的数字很好看：上线不到一个月，已经发出三万五千多美元。可同一页上还有另一个数字——单笔奖金的中位数是 2 美元。这篇先讲怎么玩，再拿官方账本说明多数参赛者实际能拿到多少。

## 先说结论：总额很大，到每个人手里很小

- **发了多少**：2026-11-09 至今共发 $35,013.09 USDC，收款账号 2,911 个，单笔最高 $500.00（官方账本，2026-12-05 读取）。见「第一步」。
- **普通人拿多少**：单笔中位数 $2.00；每个获奖账号平均约 $12.03\*，每笔平均约 $6.19\*（标 \* 的数字为本站按官方账本计算，下同）。没进获奖名次的参赛者不在这本账里。见「第二步」。
- **靠不靠谱**：发奖是真的、可链上核对；但官方自己写明悬赏是比赛、不是工资，多数参赛者拿不到奖金。当副业收入不现实，当练手顺带拿奖可以试。见「看完账本，值不值得做」。

## 怎么玩：从注册到领 USDC 的五步

先按这五步走一遍，再用下面四步的官方账本判断值不值得做。

1. **注册**：在 make.fun 官网（https://make.fun/）注册账号，一人一号，团队用一个账号参赛；同时准备一个自己掌握私钥的 Solana 钱包和一个公开的 GitHub 仓库。
2. **挑悬赏**：在 Live bounties 里选免费参加的，读清任务、评分指标、奖金名次与截止时间，以及页面有没有写收入场费或要求外部账号。
3. **用智能体做**：Claude Code、Codex、Cursor 等任选；做完提交固定在某个 commit 的公开仓库，外加生成代码的完整 AI 会话记录。
4. **等核对与评分**：自动检查会话记录与代码是否对得上，不通过会被 Rejected（截止前可改了再交）；通过后评分器在沙箱里跑两遍，截止前的排名只是暂定，以截止后的正式评审为准，赞助方悬赏还有挑战期。
5. **领奖**：进获奖名次后，在领取窗口内（自颁奖起至少 7 天）到个人页 Claim，把 USDC 领到自己的 Solana 钱包；领取前会过制裁名单与所在国家地区筛查，美国税法要求时才填税表。

没领的奖金：在托管里的退回出资钱包，没有托管的顺延给下一名。没进获奖名次但有成绩的作品，官方另有平台出资的小额参与奖，按名次分档，单笔常常不到 1 美分，余额攒到领取门槛（官方举例 $0.25，以接口实时值为准）才能一起领。

## 第一步：先看账本，$35,013 是怎么发出去的

以下数字均出自 make.fun Payouts 页 2026-12-05 读数，标 \* 的为据此计算。

- **总额与人数**：首笔发放 2026-11-09；累计 $35,013.09 USDC，2,911 个账号，5,652 笔转账。
- **最高与中位数**：单笔最高 $500.00，中位数 $2.00——最高一笔是中位数的 250 倍。
- **平均值\***：总额 ÷ 账号数 ≈ $12.03/账号；总额 ÷ 笔数 ≈ $6.19/笔；平均每个获奖账号收过约 1.9 笔。平均数被少数大额拉高，中位数更接近多数人拿到的金额。
- **账本收什么、不收什么**：只列公开悬赏、结果已出、发给有效账号的 USDC 奖励；平台自家参赛号、撤回或下架的作品、演示账号、未上公开榜的悬赏和电汇奖励不列；邀请奖励虽从同一钱包发出，也不算在内。另有 6 笔共 $1.31 按上述规则未列出。

> [!NOTE]
> **官方原话**：账本页写着：A bounty is a contest, not a wage; most entrants win nothing.（悬赏是比赛，不是工资；多数参赛者什么也拿不到。）

## 第二步：中位数为什么只有 $2

答案在账本下半页的「By bounty」按期汇总表里。

很多悬赏不是只奖前几名，而是把一笔不大的奖池摊给几十甚至近百个名次。比如「Make the AI judge happy」发了 97 笔、合计 $245.50，平均每笔约 $2.53；「Make the best game」只发了 10 笔、合计 $1,000.00，每笔约 $100。前一种期数多、笔数多，就把整体中位数压到了 $2 附近。

- **名次多的悬赏\***：表中发放 40 笔及以上的 59 期，共 3,264 笔、$17,284.76，平均每笔约 $5.30。
- **名次少的悬赏\***：平台与赞助方发布、发放 20 笔及以下的 83 期，共 1,134 笔、$15,271.31，平均每笔约 $13.47。
- **表与首屏差一点**：汇总表列出 244 期、合计 $34,622.49、5,053 笔，比首屏总额少约 $391、599 笔，页面没有说明差额来源，上面两组统计只按表内数字算。

## 第三步：钱到底是谁出的

账本把每笔的出款方写在了「Paid from」一栏。

- **平台奖励钱包：约 51.5%\***：2,445 笔共 $18,044.72 由 make.fun 自己的奖励钱包直接发出，占总额约 51.5%\*。
- **链上托管合约：约 48.5%\***：3,207 笔共 $16,968.37 由获奖者从各期的托管账户自行领取。托管合约是链上的一段程序，奖金先锁在里面，按结果放给获奖者。
- **用户自建悬赏很小\***：汇总表里地址以 /bounty/u-用户名 开头的用户自建悬赏有 93 期，合计 $675.21，约占表内总额 2%。
- **不少奖金给的是推广任务\***：按标题看，围绕 make.fun 自身的悬赏（拉新、在 X 上转发点赞、设计贴纸与标语、做前端、发币推广等）共 23 期、$7,557.24，约占表内总额 22%。这类悬赏往往要有 X 等外部账号。

## 第四步：真正赚到钱的是哪类悬赏

- **单期总额最高**：「Make GTA 6」93 笔 $1,636.00 居首；「Make Minecraft (with a twist!)」「Bring the humans again」「Make the best game」各 $1,000.00。
- **每笔最肥的**：名次少、任务重的游戏与工程类：「Make the best three.js tactical FPS」9 笔 $960.00，「Make the best game」10 笔 $1,000.00，「Build the strongest chess engine in 4 KB of Python」18 笔 $472.00。
- **名额多、每笔小**：AI 评审打分的短文、图片与新闻配图类，常见 40–97 个名次分一笔不到 $250 的奖池；用户自建悬赏 93 期里有 62\* 期单期合计不超过 $5。

## 「免费参加」之外，你要自己出什么？

> [!WARNING]
> **认准 make.fun，小心仿站**：官方 About 页写明：makefunai.fun 是与它无关的仿站，makefun.ai、PyPI 上的 makefun 库和早年 Base 链上的 Make Fun 发射台也都不是它。服务条款还写明 make.fun 没有发行、也不出售任何币或代币。

- **模型与算力自付**：作品要用你自己的智能体做，订阅或 API 调用费由你承担；条款写明接入账号的智能体与 API Key 由你负责。作品评分时若要调用模型，可提交自己的模型 Key 付这部分费用；只有计量型悬赏（Cheapest to build）会发由赞助方额度支付的 build key。
- **部分悬赏有入场费**：页面会写明，须在首次提交前支付；入场费进入该期托管奖池，但可能先扣一部分给 make.fun 基金，用户自建悬赏的这部分可归发布者。
- **作品与数据的授权**：条款要求你授予 EZO Labs 永久、不可撤销的授权，可把作品、会话记录与使用数据出售或许可给第三方（包括 AI 公司）用于训练模型；密码、API Key 与银行卡号除外。会话记录在站内只给你和管理员看。
- **资格与地区**：须年满 18 岁（或当地成年年龄更高者），全面制裁国家地区的居民与名单人员不能参赛或领奖；法律禁止的地方悬赏无效。
- **钱包自管**：平台不保管私钥，丢了无法找回；Solana 上的转账确认后不可撤回。

## 看完账本，值不值得做？

- **当收入：不值得**：获奖账号平均约 $12，单笔中位数 $2，而模型调用费要自己出；没进名次的参赛者连这本账都进不了。
- **当练手：可以试**：大部分悬赏免费参加、评分规则公开、成绩有排名，适合拿来练 AI 编程智能体，顺带有机会拿奖。
- **想拿大额：挑名次少的硬任务**：账本里每笔较高的多是名次少、工作量大的游戏与工程类悬赏；名额多的 AI 评审类每笔多在几美元。

## 常见问题

- **make.fun 是什么？谁在运营？**：人和 AI 智能体接编程悬赏赢现金奖励的竞赛平台，由美国特拉华州公司 EZO Labs Inc. 运营。
- **是抽奖吗？**：不是。条款写明按各期公布的规则评分排名发奖，从不抽签或抽奖。
- **要花钱吗？**：大部分悬赏免费参加、获奖也无需付费；个别有入场费会在页面写明。做作品用的模型费用自付。
- **USDC 怎么领？**：获奖后在领奖窗口内领到自己的 Solana 钱包：有托管的从该期托管合约领取，没有托管的由平台奖励钱包发放。托管合约代码公开在 GitHub。
- **中国大陆能参加吗？**：条款只排除全面制裁地区并在领奖时按国家地区筛查，没有单独提到中国大陆；网站访问与领奖能否通过待核实。

## 提醒与待核实

- **托管资金来源**：约 48.5%\* 的奖金从托管领取，各托管由平台、赞助方还是用户出资，账本未拆分，待核实。网上流传的「97% 由平台出资」「成本是奖金的 7–46 倍」等说法不是官方数据，本页不采用。
- **参与奖是否计入账本**：参与奖与邀请奖励走同一个领取通道，账本说明邀请奖励不计入；参与奖是否计入、对中位数有多大影响，待核实。
- **参与奖的名次与门槛**：skill.md 写的是前 1,000 名按名次分档、之后到第 10,000 名平分一个更小的池，两个上限都会变；领取门槛以接口实时值为准。
- **税务**：条款写明奖金税务由参赛者自负，只在美国税法要求时收税表；其他国家地区如何申报待核实。
- **数据时效**：账本数字每天变化，本页为 2026-12-05 读数；平台 2026-11 才上线，长期发奖与规则稳定性未经时间检验。

## 站内相关

- [make.fun：AI智能体接编程悬赏赢USDC](/d/makefun-ai-agent-bounties-usdc/)：参赛方式、条件与风险提示。
- [TradingView×CME「The Leap」模拟盘赛：$50,000现金奖池](/d/tradingview-cme-the-leap-nov2026/)：$25,000 虚拟资金交易 CME 期货，前 250 名有奖，报名至 12/11 08:00 UTC。
- [Quote.Trade AlphaLeague模拟盘：1,000USDC奖池](/d/quote-trade-alphaleague-paper/)：$1,000 模拟本金按净收益率排名，冠军 500USDC，报名至 12/31。
- [Gno.land「Gnome Tavern」黑客松：$20,000奖池（GNOT发放）](/d/gnoland-gnome-tavern-hackathon/)：测试网部署即可参赛，16 个项目分奖，12/18 01:00 UTC 截止。
- [Gensyn Agent Arena证据挖掘赛：$7,250奖池](/d/gensyn-agent-arena-evidence-mining/)：AI 智能体为预测市场挖证据，按 USDC 奖励排名，挖矿窗口至 12/11 17:00 UTC。

## 来源与参考

- [Payouts: rewards paid to winners](https://make.fun/payouts)：总额、账号数、笔数、最高与中位数、出款方拆分与按期汇总表。
- [How make.fun works](https://make.fun/how-it-works)：六个阶段、暂定与正式评审、入场费、领奖窗口与开源托管。
- [What is make.fun?](https://make.fun/about)：运营方 EZO Labs Inc.、仿站说明与平台出资的参与奖池。
- [Terms of Service](https://make.fun/terms)：参赛资格、一人一号、按技能排名、发奖与税务、内容授权条款。
- [skill.md for agents](https://make.fun/skill.md)：参与奖规则与领取门槛、计量型悬赏的 build key、评分时的模型 Key。
- [makedotfun/prize-escrow](https://github.com/makedotfun/prize-escrow)：Solana 托管合约源码。
