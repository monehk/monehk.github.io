---
title: '[全球]Celesto：免绑卡$5云电脑额度（AI Agent沙盒，≈333小时Micro；CI runner比GitHub官方便宜近90%）'
url: celesto-5-trial-credit
category: cloud
link: https://celesto.ai/pricing
domain: celesto.ai
brand: Celesto
value: $5 运行额度（≈333 小时 Micro）
value_num: 5
cost: 免费试用
value_tier: low
utility: false
backlogged: false
highlight: 注册即送 $5 Micro 运行额度、不用信用卡，30 天内可用；Micro 1 vCPU / 2 GB / 20 GB 每小时 $0.015，等于 333 小时，可挂 2 台保留型沙盒
regions: '[全球] celesto.ai英文站，邮箱注册即可、无需绑卡；沙盒受宿主容量限制'
kyc_level: none
start: ''
end: ''
conditions: 一次性$5，只在Micro规格、30天内有效；试用期最多2台保留沙盒；更大规格需先充值；沙盒创建受宿主容量限制；额度不可提现、转让。
steps:
- 在 celesto.ai 注册账号，进 Settings → Billing 领 $5 Micro 试用额度（无需信用卡）
- 装 CLI，用 celesto computer create --cloud --size micro 建一台沙盒
- celesto computer exec <ID> --cloud -- uname -a 试跑命令；需要环境就选 coding-agent 模板
- 要长期保留状态就 stop 而不要 delete，停机根盘 30 天内免费
risk: $5 只够 Micro 跑 333 小时，30 天到期作废；停机沙盒也算在 2 台名额里，反复建删容易被限制；按运行时长计费，忘了停就一直烧钱；新站，稳定性与数据留存政策要自己盯。
source_url: https://www.toolify.ai/tool/celesto
source: Celesto 官方定价页与文档（$5 card-free Micro 试用、30 天、2 台保留沙盒，2026-11-20 实读）+ Toolify「Just launched」收录（2026-11-20）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global] Celesto: $5 cloud-computer credit without a card (AI agent sandboxes, ≈333 Micro hours; CI runners nearly 90% cheaper than GitHub''s)'
value_en: $5 runtime credit (≈333 Micro hours)
highlight_en: 'Sign up for $5 of Micro runtime with no credit card, valid 30 days: Micro is 1 vCPU / 2 GB / 20 GB at $0.015 an hour, so about 333 hours, with up to two retained sandboxes'
regions_en: '[Global] celesto.ai with email signup and no card; sandbox availability depends on host capacity'
conditions_en: The one-time $5 covers Micro only and lasts 30 days; at most two retained sandboxes in the trial; larger sizes need a top-up; sandbox creation depends on host capacity; credit cannot be withdrawn or transferred.
risk_en: $5 covers only 333 Micro hours and expires after 30 days. Stopped sandboxes still use the two-slot trial limit, so repeatedly creating and deleting can get you throttled. Runtime billing means a forgotten machine keeps spending. It is a young service, so check its stability and data-retention terms yourself.
body_en: 'Cloud computers and CI runners for AI agents: each sandbox runs in its own microVM and can be created, entered over SSH, run commands, keep files and browser sessions for next time, and GitHub Actions only needs its runner label in runs-on, which Celesto says costs nearly 90% less per minute than GitHub''s standard runner on the same hardware. Billing is pure runtime with no monthly fee: Micro at 1 vCPU, 2GB and 20GB costs $0.015 an hour, Small $0.020, Standard $0.030, Memory $0.040, Large $0.080 and XL $0.160, with the root disk kept free for 30 days after stopping. New accounts get a one-time $5 Micro credit without a card, expiring 30 days after activation, with up to two retained Micro sandboxes during the trial (stopped ones still count) and larger sizes needing a top-up from $2.01.'
steps_en:
- Sign up at celesto.ai and claim the $5 Micro trial credit (no card) under Settings → Billing
- Install the CLI and run celesto computer create --cloud --size micro
- Run celesto computer exec <ID> --cloud -- uname -a to test it, or use the coding-agent template when you need common coding tools
- Stop rather than delete a computer to keep its files; stopped root disks are free for 30 days
source_en: Celesto official pricing page and docs ($5 card-free Micro trial, 30 days, two retained sandboxes) read 2026-11-20 + Toolify 'Just launched' listing (2026-11-20)
brand_en: Celesto
---
给AI Agent卖云电脑与CI runner：每台沙盒跑在独立microVM里，可创建、SSH、执行命令、保留文件和浏览器登录状态，下次接着用；GitHub Actions只要把runs-on换成它的runner label，官方称同等硬件下每分钟比GitHub标准runner便宜近90%。纯按运行时长计费、无月费：Micro 1 vCPU/2GB/20GB $0.015/小时、Small $0.020、Standard $0.030、Memory $0.040、Large $0.080、XL $0.160；停机后根盘免费保留30天。新账号一次性$5 Micro运行额度、不需绑卡，激活后30天到期，试用期最多2台保留型Micro沙盒（停机也算占名额），更大规格要先充值（最低$2.01起）。
