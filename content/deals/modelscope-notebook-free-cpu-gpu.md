---
title: '[中国区]魔搭Notebook免费算力：CPU长期免费＋GPU 36小时'
url: modelscope-notebook-free-cpu-gpu
category: ai
link: https://www.modelscope.cn/docs/notebook/intro
domain: modelscope.cn
brand: ModelScope 魔搭
value: 8 核 32G CPU 长期免费＋24G 显存 GPU 36 小时
value_num: 30
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: 魔搭新用户绑定阿里云账号后领免费 Notebook：8 核 32G CPU 环境长期可用，PAI-DSW GPU（24G 显存）36 小时或 EAIS GPU（16G 显存）64 小时，/mnt/workspace 有 100GB 持久存储
regions: '[中国区] 魔搭账号＋绑定阿里云'
kyc_level: cn_ok
platform_requirement:
- web
geo_restriction:
- CN
start: ''
end: ''
conditions: 需魔搭账号并授权绑定阿里云账号（授权时勾选全部选项）；单个实例最长运行 10 小时，闲置超过 1 小时自动关机；GPU 额度用完只能转 CPU 或付费；只能在魔搭 Notebook 内使用。
steps:
- 登录 modelscope.cn，进入「个人中心 > 我的 Notebook」
- 按提示绑定阿里云账号，授权页勾选全部选项
- 领取免费额度后选 CPU 或 GPU 环境启动实例
- 代码与模型放 /mnt/workspace，不用时手动关机省 GPU 时长
risk: 官方称这是限时免费算力，额度与规格可能调整；阿里云账号是否必须实名或 +86 手机号（待核实）；免费存储无 SLA，重要数据自行备份；外网访问受限，从 Hugging Face 拉模型会失败；忘关实例会白耗 GPU 时长。
source_url: https://www.modelscope.cn/docs/notebook/intro
source: 魔搭官方文档 Notebook Introduction（2026-12-04 实读：For each new user，CPU 8 cores 32GB long-term usage；GPU PAI-DSW 24GB VRAM 36 hours / EAIS 16GB VRAM 64 hours；PAI-DSW /mnt/workspace 100GB 免费持久存储、无 SLA、365 天不活跃可能清理；需绑定阿里云并勾选全部授权；单实例最长 10 小时、闲置 1 小时自动关机）
last_verified: '2026-12-04'
verified: true
draft: false
title_en: '[China] ModelScope Notebook: Free CPU Plus 36 GPU Hours'
value_en: 8-core 32GB CPU long-term + 36 hours of 24GB GPU
highlight_en: 'New ModelScope users who link an Alibaba Cloud account get free notebooks: an 8-core, 32GB CPU environment for long-term use plus 36 GPU hours on PAI-DSW (24GB VRAM) or 64 hours on EAIS (16GB VRAM), with 100GB of persistent storage'
regions_en: '[China] ModelScope + linked Alibaba Cloud'
conditions_en: A ModelScope account linked to an Alibaba Cloud account, with every permission ticked on the authorisation page; each instance runs at most 10 hours and shuts down after an hour idle; once GPU hours are gone you switch to CPU or pay; usable only inside ModelScope Notebook.
risk_en: ModelScope calls this limited-time free compute, so quotas and specs may change; whether the Alibaba Cloud account needs real-name verification or a +86 number (to be confirmed); free storage has no SLA, so back up important data; outside access is restricted and pulling models from Hugging Face fails; leaving instances running burns GPU hours.
body_en: ModelScope's documentation says every new user gets starter compute from its cloud partners. On both PAI-DSW and EAIS notebooks the CPU environment is 8 cores and 32GB, for long-term use; the GPU environment is 8 cores, 32GB RAM and 24GB VRAM for 36 free hours on PAI-DSW, or 16GB VRAM for 64 free hours on EAIS. PAI-DSW instances keep 100GB of free persistent storage under /mnt/workspace, and anything elsewhere is wiped at shutdown; EAIS has no persistent storage. ModelScope libraries are preinstalled, you get root, and access to outside sites such as Hugging Face and GitHub is restricted.
steps_en:
- Sign in at modelscope.cn and open My Notebook in your personal console
- Link an Alibaba Cloud account when prompted and tick every permission
- Claim the free quota and start a CPU or GPU instance
- Keep code and models in /mnt/workspace and shut instances down when idle to save GPU hours
source_en: 'ModelScope official Notebook Introduction docs (read 4 December 2026: for each new user, an 8-core 32GB CPU for long-term use; GPU 24GB VRAM for 36 hours on PAI-DSW or 16GB VRAM for 64 hours on EAIS; 100GB persistent storage under /mnt/workspace on PAI-DSW with no SLA and possible clean-up after 365 days inactive; Alibaba Cloud linking with all permissions; 10-hour instance limit and auto shutdown after 1 hour idle)'
brand_en: ModelScope (Alibaba)
---
每个新用户获合作云产品的免费初始算力：PAI-DSW 与 EAIS 的 CPU 环境都是 8 核 32G、长期可用；GPU 环境 PAI-DSW 为 24G 显存免费 36 小时，EAIS 为 16G 显存免费 64 小时（均 8 核 32G）。PAI-DSW 在 /mnt/workspace 给 100GB 持久存储，其他路径关机即清，EAIS 不持久化。预装 ModelScope 开发包、默认 root，Hugging Face、GitHub 等外网访问受限。
