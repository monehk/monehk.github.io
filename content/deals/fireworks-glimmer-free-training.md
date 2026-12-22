---
title: '[全球]Fireworks Free Weights Club：Muse Glimmer 30B训练全免（SFT/DPO/RL，至2026-11-30）'
url: fireworks-glimmer-free-training
category: ai
link: https://fireworks.ai/blog/train-muse-glimmer-for-free
domain: fireworks.ai
brand: Fireworks AI
value: 免训练费（LoRA SFT 原价 $3/百万训练 tokens）
value_num: 20
cost: 真正免费
value_tier: mid
utility: false
backlogged: false
highlight: Fireworks 的 Free Weights Club 首期：多模态 Muse Glimmer 30B 用 SFT、DPO、RL 训练都不要钱，到 2026-11-30 截止，免绑卡；拿来跑自己的 LoRA 微调实验够了
regions: '[全球] 注册Fireworks账号即可，无卡要求'
kyc_level: none
start: '2026-10-20'
end: '2026-11-30'
conditions: 注册Fireworks账号、免绑卡；免费只覆盖训练——推理以及训练中的评估采样都按token单独计费；Serverless上Muse Glimmer 30B自2026-09-25起已下架；博客写SFT/DPO/RL全免但cookbook只明确LoRA SFT免费，DPO/RL以任务创建页计费提示为准。
steps:
- 注册 Fireworks 账号（免绑卡）
- 在 Managed Training 或 Serverless Training API 里选 `accounts/fireworks/models/muse-glimmer-30b`
- 准备 chat JSONL 数据，启动 LoRA SFT（可用官方 cookbook 的 muse_glimmer starter）
- 看 launch 打印的采样 token 费用行，确认只有评估采样计费
- 把训练好的 LoRA promote 成模型；要对外服务再开 on-demand 部署
risk: 只免训练，推理和评估采样照价收费，跑大评估集会出账单；训练完要上线还得按 GPU 小时部署；博客与文档对 DPO/RL 是否覆盖口径不一致；11-30 之后启动的任务不再免费。
source_url: https://docs.fireworks.ai/fine-tuning/training-api/cookbook/muse-glimmer
source: Fireworks 官方博客（2026-10-20，11-17 更新）+ 官方 cookbook 与模型页促销说明（2026-11-20 核对）+ that.promo / Token Thrift 2026-11-19 复核；2026-11-26复核：官方博客仍写「free SFT, DPO, and RL through November 30」；2026-11-28 复核：官方博客仍写「free SFT, DPO, and RL through November 30」
last_verified: '2026-11-28'
verified: true
draft: false
title_en: '[Global] Fireworks Free Weights Club: train Muse Glimmer 30B free (SFT/DPO/RL through 11/30)'
value_en: Free training (LoRA SFT normally $3 per million training tokens)
highlight_en: 'Fireworks'' Free Weights Club opens with multimodal Muse Glimmer 30B: SFT, DPO and RL training are free through 2026-11-30 with no credit card, enough for your own LoRA experiments.'
regions_en: '[Global] A Fireworks account with no card required'
conditions_en: A Fireworks account without a card; free applies to training only, with inference and in-training evaluation sampling billed by token; Muse Glimmer 30B left serverless on 25 September 2026; the blog says SFT, DPO and RL, while the cookbook names only LoRA SFT, so follow the job page's billing.
risk_en: Only training is free; inference and evaluation sampling are charged and a large eval run will create a bill. Serving the tuned model bills per GPU-hour. The blog and docs differ on whether DPO and RL are covered. Jobs started after 11-30 are no longer free.
body_en: 'Fireworks'' blog post Train Muse Glimmer for free opens Free Weights Club: the multimodal 30B Muse Glimmer trains free with SFT, DPO and RL until 30 November 2026, without a card, through Managed Training in the UI or API for SFT or the Serverless Training API for your own loop. The docs and cookbook add that LoRA SFT is free in the UI and Serverless Training API only for jobs started before 2026-12-01T00:00:00-08:00, with the scripts refusing later starts without --allow-paid. Its sample trains a LoRA on the Kalshi forecasting cookbook and lifts accuracy on unseen questions from 53.2% to 58.3%, 11.2 points above the Jev baseline. Training yields a LoRA adapter that can be promoted to a model, though serving it still needs an on-demand deployment billed by GPU hour.'
steps_en:
- Register a Fireworks account (no card)
- In Managed Training or the Serverless Training API, pick accounts/fireworks/models/muse-glimmer-30b
- Prepare chat JSONL data and start a LoRA SFT job (the muse_glimmer starter in the cookbook works)
- Read the cost line the launcher prints and confirm only evaluation sampling is billed
- Promote the LoRA adapter to a model; open an on-demand deployment only if you need to serve it
source_en: 'Fireworks official blog (2026-10-20, updated 2026-11-17) + official cookbook and model page promotion notes (checked 2026-11-20) + that.promo and Token Thrift re-checks 2026-11-19 | Re-checked 2026-11-28: the blog still says free SFT, DPO, and RL through November 30.'
---
Fireworks官方博客《Train Muse Glimmer for free》宣布Free Weights Club首期：Muse Glimmer 30B（多模态、30B量级）在2026-11-30前用SFT、DPO与RL训练全部免费，无需信用卡，可用Managed Training（网页端或API）跑SFT，也可用Serverless Training API自己写训练循环。官方文档与cookbook补充：LoRA SFT在UI与Serverless Training API上免费，仅对2026-12-01T00:00:00-08:00之前启动的任务生效（脚本默认拒绝之后启动，除非加--allow-paid）。官方样板：用Kalshi预测题cookbook训练一轮LoRA，在未见过的题目上把准确率从53.2%提到58.3%，比对照组Jev高11.2个百分点。训练产物是LoRA adapter，可promote成模型，但对外提供服务仍需on-demand部署（按GPU小时计费）。
