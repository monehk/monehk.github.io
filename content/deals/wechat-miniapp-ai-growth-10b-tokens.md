---
title: '[中国区]微信小程序成长计划：免费领10亿Token+10万张生图，6个月有效'
url: wechat-miniapp-ai-growth-10b-tokens
category: ai
link: https://developers.weixin.qq.com/miniprogram/dev/wxcloudservice/wxcloud/billing/ai-inspire-plan.html
domain: developers.weixin.qq.com
brand: WeChat
value: 10亿Token+10万张生图（6个月）
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 二期（7/1–12/31）报名即得AI资源包：10亿混元Token+10万张生图，6个月有效；没有云开发环境另送6个月个人版环境，已有环境给¥120代金券。
regions: '[中国区] 微信公众平台报名，个人与企业主体均可；类目限文娱、工具、社交、深度合成、资讯虚拟'
kyc_level: none
start: '2026-07-01'
end: '2026-12-31'
conditions: 需有已注册的小程序并完成主体信息，个人与企业主体均可；类目限文娱、工具、社交、深度合成、资讯虚拟；一个小程序账号仅限一次，领取后不能改挂其他腾讯云账号或环境；额度仅限小程序前端、云函数、云托管与云开发控制台内使用。
steps:
- 登录 mp.weixin.qq.com，左侧「行业能力」→「小程序成长计划」
- 点「参与计划」，填小程序介绍表单并提交（有云开发环境的选择要挂哪个环境）
- 到云开发控制台或微信开发者工具「云开发→AI」核对资源包是否到账
- 在云函数里用 ai.createModel("hunyuan-v3") 并把 model 设为 hy3 调用
- 进套餐用量页检查自动续费并取消
risk: 额度只能在微信小程序与云开发内部抵扣，外部工具直连会被拒或转按商业套餐扣费；生图旧模型 12/1 零点下线、hy4-preview 12/7 起按 hy4 计费；开通时可能默认勾选自动续费，需自己进用量页取消；一个小程序只能参加一次，选错环境无法改。
source_url: https://developers.weixin.qq.com/miniprogram/dev/wxcloudservice/wxcloud/billing/ai-inspire-plan.html
source: 微信开放文档「小程序成长计划」（2026-11-24 实读：二期 2026-07-01 至 12-31，10亿 Token + 10万张生图，自申请起 6 个月有效，一个小程序账号仅一次，无环境送 6 个月个人版、有其他环境发 ¥120 代金券）+ 云开发计费说明（开发阶段免费环境活动至 2026-12-31）+ IT之家与模真真报道（hy4、deepseek-v4.1-flash 可抵扣、外部调用报 AI_CHANNEL_NOT_ALLOWED）
last_verified: '2026-11-24'
verified: true
draft: false
title_en: '[China] WeChat Mini Program Growth Plan: 1 billion free tokens plus 100,000 images, valid 6 months'
value_en: 1 billion tokens + 100,000 images (6 months)
highlight_en: 'Sign up between 1 July and 31 December and get an AI resource pack: 1 billion Hunyuan tokens and 100,000 image generations, valid for six months. No cloud environment yet means six months of the Personal edition; an existing environment gets a CNY 120 CloudBase voucher.'
regions_en: '[China] Sign-up in the WeChat Official Accounts platform; individuals and companies both qualify, with categories limited to entertainment, tools, social, deep synthesis and news/virtual content'
conditions_en: You need a registered mini program with complete entity information; individuals and companies both qualify, and the category must be entertainment, tools, social, deep synthesis or news/virtual. One entry per mini program account, and the pack cannot later be moved to another Tencent Cloud account or environment. Usage is limited to the mini program front end, cloud functions, CloudBase hosting and the CloudBase console.
risk_en: The allowance is deducted only inside WeChat mini programs and CloudBase, so external tools are refused or billed at commercial rates. The older image models go offline at midnight on 1 December and hy4-preview switches to hy4 billing on 7 December. Auto-renewal may be pre-ticked at activation, so cancel it yourself, and the one-shot enrolment cannot be moved if you pick the wrong environment.
body_en: 'Register in the WeChat Official Accounts platform under Industry Capabilities, then Mini Program Growth Plan, and submit the short form to receive the AI resource pack: 1 billion tokens and 100,000 Hunyuan image generations, valid six months from approval. Tokens cover hy3, hy4-flash, hy4 and other Hunyuan models, and developers report deepseek-v4.1-flash is also deducted from the pack. Accounts without a CloudBase environment get six months of the Personal edition; picking the development-stage free environment upgrades it to Personal edition, and any other environment earns a CNY 120 voucher instead. Each mini program account can join only once, and second-phase stock is plentiful but first come, first served.'
steps_en:
- Log in to mp.weixin.qq.com and open Industry Capabilities, then Mini Program Growth Plan
- Click Join and submit the short description form, choosing the CloudBase environment to attach
- Check the AI resource pack in the CloudBase console or the AI tab of the WeChat developer tools
- Call ai.createModel("hunyuan-v3") in a cloud function with model set to hy3
- Open the plan usage page and cancel auto-renewal
source_en: 'WeChat official documentation for the Mini Program Growth Plan (read 24 November 2026: second phase 1 July to 31 December, 1 billion tokens plus 100,000 images, valid six months, one entry each, six months of Personal edition or a CNY 120 voucher) + CloudBase billing documentation (development-stage free environment until 31 December 2026) + IT Home and Mozhenzhen reports (hy4 and deepseek-v4.1-flash coverage, AI_CHANNEL_NOT_ALLOWED outside allowed environments)'
---
在微信公众平台「行业能力→小程序成长计划」填表报名即得AI资源包：10亿Token与10万张混元生图，自申请起6个月有效；Token可抵扣hy3、hy4-flash、hy4等混元系列，社区实测还可抵扣deepseek-v4.1-flash。没有云开发环境的送6个月个人版环境，报名时选开发阶段免费体验的环境会自动升级为个人版，已有其他环境则发¥120云开发代金券。一个小程序账号只能参加一次，二期名额充足但先到先得。
