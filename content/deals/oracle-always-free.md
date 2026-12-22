---
title: '[全球]Oracle Cloud永久免费：2核ARM+200GB'
url: oracle-always-free
category: cloud
link: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
domain: oracle.com
brand: Oracle
value: $300 额度
value_num: 300
cost: 免费试用
funding_requirement: card_verify
value_tier: high
utility: true
backlogged: false
highlight: 长期免费 2 OCPU/12GB ARM 或 2 台 AMD 小机，另送 $300/30 天
regions: '[全球] 全球商业区域（美国政府云不适用）；A1仅限主区域，韩国春川不可用'
kyc_level: none
start: '2019-09-01'
end: ''
conditions: 需信用卡验证；Always Free资源只能开在主区域；7天内95分位CPU与网络利用率均低于20%（A1还看内存）的实例可能被回收；容量紧张时开不出实例属正常。
steps:
- 注册 Oracle Cloud，选择合适的主区域（决定延迟与可开型号）
- 在 Compute 里创建 VM.Standard.A1.Flex（2 OCPU/12GB）或微实例
- 挂载 200GB 块存储内的引导卷
- 试用期结束前把 A1 控制在 2 OCPU/12GB 内以免被删
risk: 2026-07 起 ARM 免费额度已下调为 2 OCPU/12GB（原 4 OCPU/24GB），旧的 4 核实例会被停用并在 30 天后删除；闲置实例可能被回收。
source_url: https://community.oracle.com/customerconnect/discussion/970310/oci-always-free-updated-ampere-a1-compute-allocation
source: Oracle 官方 Always Free 文档 + 2026-07-21 官方调整公告
last_verified: '2026-12-02'
verified: true
draft: false
title_en: '[Global] Oracle Cloud always free: 2 ARM cores + 200GB'
value_en: $300 credit
highlight_en: Always-free 2 OCPU/12GB ARM or 2 small AMD instances, plus $300 for 30 days
regions_en: '[Global] Commercial regions worldwide (US government cloud excluded); A1 only in the home region, not Chuncheon'
conditions_en: Card verification required; Always Free resources run only in the home region; instances whose 95th-percentile CPU and network use stay under 20% for seven days (memory too for A1) can be reclaimed; capacity shortages that block new instances are normal.
risk_en: Since 2026-07 the free ARM allowance is 2 OCPU/12GB (was 4 OCPU/24GB); older 4-core instances are stopped and deleted after 30 days, and idle instances can be reclaimed.
body_en: Always Free includes 1,500 OCPU hours and 9,000 GB hours a month (an ARM A1 instance of 2 OCPU and 12GB), up to two AMD micro instances, 200GB of block storage, object storage and load balancing; new accounts also get $300 for 30 days.
steps_en:
- Sign up for Oracle Cloud and pick a suitable home region (it sets latency and which shapes you can launch)
- Create a VM.Standard.A1.Flex (2 OCPU/12GB) or a micro instance under Compute
- Attach a boot volume within the 200GB of block storage
- Before the trial ends, keep A1 within 2 OCPU/12GB so it isn't deleted
source_en: Oracle official Always Free documentation + official change notice of 2026-07-21
---
Always Free每月含1,500 OCPU小时+9,000 GB小时（等效2 OCPU/12GB的ARM A1实例）、最多2台AMD微实例、200GB块存储、对象存储与负载均衡；新注册另送$300、30天试用额度。
