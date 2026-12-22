---
title: '[全球/中国区]小米MiMo-V2.5-TTS语音合成API限时免费：3个模型、RPM 100、不耗套餐额度'
url: xiaomi-mimo-tts-free-api
category: ai
link: https://mimo.mi.com/models/zh-CN/mimo-v2.5-tts
domain: mimo.mi.com
brand: Xiaomi MiMo
value: 限时免费
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: mimo-v2.5-tts（预置精品音色）、-voicedesign（一句话设计音色）、-voiceclone（少样本复刻）三个语音合成模型 API 限时免费，不消耗 Token Plan 的 Credit，单模型 RPM 100 / TPM 10M
regions: '[全球/中国区] 小米MiMo开放平台（国内站与海外站分开计费与注册）'
kyc_level: cn_ok
start: ''
end: ''
conditions: 需注册小米MiMo开放平台并创建API Key（国内站需国内手机号）；「限时免费」由官方单方设定与结束、未公布结束日期；音色复刻与设计不得用于未经授权的他人声音；商用与合规责任在调用方；流式调用需指定pcm16以便拼接。
steps:
- 在 mimo.mi.com 注册开放平台账号并创建 API Key
- 用 OpenAI SDK 指向 base_url https://api.xiaomimimo.com/v1，model 填 mimo-v2.5-tts（或 -voicedesign / -voiceclone）
- 把待合成文本放进 role=assistant，风格要求放进 role=user，audio 里指定格式与音色
- 在控制台「账单明细」核对用量仍为 0，确认限时免费仍生效
risk: 「限时免费」随时可能结束或转按量计费，官方没有承诺期限，接入前先看定价页；RPM 100 并发有限，长文本需排队；音色复刻涉及他人声音授权，平台可能追加审核；国内站要国内手机号，海外站按美元计费，两站额度不互通。
source_url: https://mimo.mi.com/docs/zh-CN/quick-start/usage-guide/audio/speech-synthesis-v2.5
source: 小米 MiMo 官方模型页《MiMo-V2.5-TTS》与《API 定价》页（2026-11-18 更新：TTS 系列限时免费、模型参数 RPM 100 / TPM 10M）+ 官方《用量与额度》FAQ（2026-11-19：TTS 不消耗套餐 Credit）
last_verified: '2026-11-20'
verified: true
draft: false
title_en: '[Global/CN] Xiaomi MiMo-V2.5-TTS speech API is free for a limited time: three models, RPM 100, no plan credits consumed'
value_en: Free for a limited time
highlight_en: Three MiMo-V2.5-TTS speech models are free for a limited time and skip Token Plan credits, at RPM 100 and TPM 10M per model
regions_en: '[Global/CN] Xiaomi''s MiMo platform (China and international sites bill and register separately)'
conditions_en: Register on Xiaomi's MiMo platform and create an API key (a mainland number for the China site); the limited free period is set and ended unilaterally with no date published; cloning and designing voices must not copy anyone without permission; commercial and compliance responsibility rests with the caller; streaming needs pcm16 for concatenation.
risk_en: The free period can end or switch to per-use billing at any time with no committed end date, so check the pricing page before building on it; RPM 100 limits concurrency and long texts queue; voice cloning raises consent issues and may face extra review; the domestic site needs a mainland phone number and the overseas site bills in USD with separate quotas.
body_en: 'Xiaomi''s MiMo platform lists three MiMo-V2.5-TTS models as free for a limited time: mimo-v2.5-tts synthesises preset premium voices including a singing mode, -voicedesign creates a new voice from a text description and -voiceclone reproduces a target voice from a few audio samples. The API pricing page, updated 18 November 2026, still says the TTS series is free for a limited time, and the usage FAQ of 19 November says the whole TTS line consumes no plan credits. Each model takes 8K tokens of context, outputs up to 8K, runs at 100 RPM and 10M TPM. The API is OpenAI-compatible at https://api.xiaomimimo.com/v1, with text to speak in the assistant role and a user message for style such as speed, emotion or role-play.'
steps_en:
- Register on mimo.mi.com and create an API key
- Point the OpenAI SDK at base_url https://api.xiaomimimo.com/v1 with model mimo-v2.5-tts (or -voicedesign / -voiceclone)
- Put the text in role=assistant and style instructions in role=user, and set format and voice under audio
- Check the console billing detail to confirm usage still bills at zero, i.e. the promotion is still live
source_en: 'Xiaomi MiMo official model page, API pricing page (updated 2026-11-18: TTS series free for a limited time, RPM 100 / TPM 10M) and the usage-and-quota FAQ (2026-11-19: TTS does not consume plan credits)'
---
小米MiMo开放平台把MiMo-V2.5-TTS系列三个模型列为限时免费：mimo-v2.5-tts用预置精品音色直接合成（支持唱歌模式），-voicedesign用文字描述生成全新音色，-voiceclone用少量音频样本复刻目标声音。官方《API定价》页2026-11-18更新仍写「TTS系列：限时免费」，用量FAQ（11-19）也写明TTS全系列不消耗套餐Credit。单模型规格：上下文8K tokens、最大输出8K、RPM 100、TPM 10M。接口兼容OpenAI SDK，base_url https://api.xiaomimimo.com/v1，待合成文本放role=assistant，role=user可作语速、情绪、角色扮演等风格指令。
