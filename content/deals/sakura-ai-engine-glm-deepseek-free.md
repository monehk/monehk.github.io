---
title: '[日区]さくらのAI Engine免费层：GLM-5.3-Flash／DeepSeek-V4.1-Flash每月3,000次免费调用'
url: sakura-ai-engine-glm-deepseek-free
category: ai
link: https://cloud.sakura.ad.jp/news/2026/11/18/glm-5-3-flash_deepseek-v4-1-flash-1017_pubpreview/
domain: ai.sakura.ad.jp
brand: さくらのAI Engine
value: 月 3,000 次（超量 输入 ¥0.4／万 token）
value_num: 2
cost: 免费试用
value_tier: low
utility: false
backlogged: false
highlight: 日本境内数据中心跑的 GLM-5.3-Flash 与 DeepSeek-V4.1-Flash 公共预览，Chat Completions 每月 3,000 次免费，两个模型都能读图（GLM 还能读视频），OpenAI 兼容调用，适合要数据不出日本的项目
regions: '[日本区] 需日本手机号电话认证+信用卡登记；推理在日本国内数据中心，入力数据不留存'
kyc_level: cn_ok_extra
kyc_note: 需日本手机号与信用卡
start: '2026-11-18'
end: ''
conditions: 需さくら会员ID、さくらのクラウド项目、电话认证与信用卡登记；每月3,000次是Chat Completions合计；免费层超额是限流429、不自动扣费；公共预览无SLA，可能随时停止或改价；免费层有人数上限。
steps:
- 到 ai.sakura.ad.jp 申请「基盤モデル無償プラン」，用日本手机号接电话认证
- 登记信用卡（免费层不扣费），建一个クラウド项目并开通 AI Engine
- 在请求里把 model 设成 preview/GLM-5.3-Flash 或 preview/DeepSeek-V4.1-Flash-1017
- 按 OpenAI 兼容格式调 Chat Completions，注意每月 3,000 次的总量
risk: 要日本手机号与信用卡，境外用户上手成本高；3,000 次是 Chat Completions 合计，容易被多个模型摊薄；preview 模型无 SLA 且历史上下线很快（Kimi-K2.6 只活了半年）；免费层超限直接 429；申请名额有上限。
source_url: https://www.itmedia.co.jp/aiplus/article/2611/19/2000003339/
source: さくらのクラウド官方公告（2026-11-18）+ AI Engine 产品页与使用手册（2026-11-21 实读）+ ITmedia AI+（2026-11-19）
last_verified: '2026-11-21'
verified: true
draft: false
title_en: '[Japan] Sakura AI Engine free tier: GLM-5.3-Flash and DeepSeek-V4.1-Flash at 3,000 free requests a month'
value_en: 3,000 requests a month
highlight_en: GLM-5.3-Flash and DeepSeek-V4.1-Flash now run on Sakura's AI Engine as public previews with 3,000 free Chat Completions requests a month, both accepting images (GLM also video) through an OpenAI-compatible call, all inside Japanese data centres
regions_en: '[JP] Japanese phone verification and a card; inference runs in Japanese datacentres without retaining inputs'
conditions_en: A Sakura member ID, a Sakura Cloud project, phone verification and a card; the 3,000 monthly requests are shared across Chat Completions; the free tier throttles with 429s rather than charging; public previews carry no SLA and may stop or reprice; the free tier has a user cap.
risk_en: A Japanese number and card make sign-up awkward from abroad; the 3,000 requests are shared across models rather than granted per model; previews have no SLA and historically rotate fast, with Kimi-K2.6 lasting about half a year; exceeding the free plan returns 429; sign-ups are capped
body_en: Sakura Internet's notice of 18 November 2026 and AI Engine page added two public preview models, GLM-5.3-Flash and DeepSeek-V4.1-Flash-1017, on the Chat Completions endpoint with 3,000 free requests a month on the free plan (shared across both, not 3,000 each), then ¥0.4 per 10,000 input tokens and ¥4.0 per 10,000 output. The free tier also gives 10,000 embeddings calls and 50 each for speech transcription and synthesis. GLM is a 320B-parameter, 18B-active multimodal MoE reading images and video, and DeepSeek is the 1017 revision of its multimodal Flash; both are open-weight and run locally in Japan, keeping data in the country. The previous preview, Kimi-K2.6, retired on 9 November 2026 and was swapped on 18 November.
steps_en:
- Apply for the free foundation-model plan at ai.sakura.ad.jp and verify by phone with a Japanese number
- Register a card (not charged on the free plan), create a cloud project and enable AI Engine
- Set the model to preview/GLM-5.3-Flash or preview/DeepSeek-V4.1-Flash-1017 in each request
- Call Chat Completions in OpenAI-compatible form and watch the 3,000 monthly total
source_en: Sakura Cloud official announcement of 18 November 2026, the AI Engine product page and manual read 21 November 2026, and ITmedia AI+ coverage of 19 November 2026
brand_en: Sakura AI Engine
---
さくらインターネット2026-11-18公告与AI Engine产品页：新增preview/GLM-5.3-Flash与preview/DeepSeek-V4.1-Flash-1017两个公共预览模型，走Chat Completions端点，无償プラン每月3,000次请求（Chat Completions合计，不是每模型各3,000），超额按输入0.4円/万token、输出4.0円/万token；免费层同时给embeddings 10,000次、音声转写与合成各50次。GLM为320B总参/18B激活MoE、多模态（图与视频），DeepSeek为1017修订版多模态Flash；均开放权重、在日本本地推理，数据不出日本。上一预览模型Kimi-K2.6在2026-11-09下线、11-18换成这两个。
