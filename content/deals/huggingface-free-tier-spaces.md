---
title: '[全球]Hugging Face免费层：Space免费CPU+ZeroGPU共享卡，模型/数据集公开托管不收费'
url: huggingface-free-tier-spaces
category: ai
link: https://huggingface.co/pricing
domain: huggingface.co
brand: Hugging Face
value: 免费 CPU Space + ZeroGPU
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 免费账号可开 CPU Basic Space（2 vCPU／16GB 内存）、用 ZeroGPU 共享 RTX Pro 6000（48GB／96GB，配额内免费）、公开模型与数据集免托管费，私有仓库送 100GB；免费用户没有每月推理额度
regions: '[全球] 在线；ZeroGPU 需 Gradio SDK，部分模型有地区限制'
kyc_level: none
identity_requirement: email
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 免费账号即可；ZeroGPU 只支持 Gradio SDK；托管 ZeroGPU Space 需邮箱验证且账号满 30 天；Inference Providers 免费用户无月度额度，按量需先购买；公开仓库大文件要「对社区有价值」，滥用会被限。
steps:
- 注册 Hugging Face 免费账号并验证邮箱
- 新建 Space，SDK 选 Gradio，硬件选 CPU Basic（免费）或 ZeroGPU
- 代码里用 @spaces.GPU 装饰需要显卡的函数，调用时才分配 GPU
- 要调 Inference Providers 就先在 Billing 买 credits（免费账号无月度赠送）
risk: ZeroGPU 是共享卡，排队与日配额随平台负载变化，长任务可能被中断；免费账号无 Inference Providers 月度额度，「每月免费推理」是 PRO 权益；公开托管是 best-effort，官方可要求清理滥用的大文件；ZeroGPU 只兼容 Gradio，且版本受限。
source: Hugging Face 官方定价页与文档
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Hugging Face free tier: free CPU Spaces, shared ZeroGPU, free public model hosting'
value_en: Free CPU + ZeroGPU
highlight_en: A free account gets CPU Basic Spaces (2 vCPU, 16GB RAM), ZeroGPU access to shared RTX Pro 6000 cards (48GB or 96GB within quota) and free public model/dataset hosting plus 100GB of private storage; free users get no monthly inference credits.
regions_en: '[Global] Online; ZeroGPU needs the Gradio SDK and some models are region-restricted'
conditions_en: A free account is enough; ZeroGPU supports Gradio only; hosting ZeroGPU Spaces needs a verified email and a 30-day-old account; free users get no monthly Inference Providers credit and must buy credits for pay-as-you-go; large public files must be useful to the community or risk limits.
risk_en: ZeroGPU is shared hardware, so queues and daily quotas vary with load and long jobs can be interrupted. Free accounts get no monthly Inference Providers credit; the monthly inference allowance is a PRO benefit. Public hosting is best-effort and Hugging Face can ask you to clean up abusive large files. ZeroGPU works only with Gradio and limited versions.
body_en: 'Per the official pricing page and docs: CPU Basic Spaces are free with 2 vCPU and 16GB RAM. ZeroGPU is free for all users and allocates half or a full NVIDIA RTX Pro 6000 Blackwell (48GB or 96GB) on demand; only PRO gets 8x the daily quota and top queue priority. To host your own ZeroGPU Space, a free account with a verified email and at least 30 days of age can run 2, while PRO allows 10. Public models and datasets are hosted free on a best-effort basis and private repos include 100GB free. Free users get no monthly Inference Providers credit; the USD 2 a month is a PRO benefit.'
steps_en:
- Create a free Hugging Face account and verify your email
- Create a Space, choose the Gradio SDK and pick CPU Basic (free) or ZeroGPU
- Decorate GPU functions with @spaces.GPU so a GPU is allocated only when called
- To call Inference Providers, buy credits in Billing first; free accounts get no monthly credit
source_en: Hugging Face official pricing page and docs
---
官方定价页与文档：CPU Basic Space 免费给 2 vCPU、16GB 内存；ZeroGPU 对所有用户免费，按需分配半张或整张 RTX Pro 6000 Blackwell（48GB／96GB），PRO 才有 8 倍日配额与优先队列。自己托管 ZeroGPU Space，邮箱已验证且账号满 30 天的免费账号可开 2 个，PRO 可开 10 个。公开模型／数据集为 best-effort 免费托管，私有仓库免费 100GB。Inference Providers 免费用户没有每月赠送额度，要用得先买 credits；$2/月是 PRO 的权益。
