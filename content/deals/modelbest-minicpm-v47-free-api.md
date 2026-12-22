---
title: '[全球]面壁MiniCPM-V 4.7视觉模型API限时免费：1B与35B-A3B输入输出0积分、256K上下文'
url: modelbest-minicpm-v47-free-api
category: ai
link: https://platform.modelbest.cn/models
domain: modelbest.cn
brand: ModelBest
value: 两款视觉模型API限时0积分，另送100积分（未公布截止日）
value_num: 20
cost: 真正免费
value_tier: mid
utility: true
backlogged: false
highlight: ModelBest开放平台的MiniCPM-V-4.7-1B与35B-A3B在模型库里标成is_free，输入输出单价都是0，调用不扣积分；支持图片与视频输入、256K上下文，OpenAI与Anthropic两种协议都能直调
regions: '[全球] 国内站与国际站均可调用，不限地区'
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
conditions: 国内站需大陆手机号验证码登录（邮箱注册也要绑手机号）；国际站可邮箱/Google/GitHub注册，是否需手机号两篇报道说法不一；免费为限时活动，官方未公布截止日，只承诺变动前一周公告；限时免费的是这两款模型，其他模型照常扣积分。
steps:
- 打开 platform.modelbest.cn（海外用 platform.modelbest.ai）注册并完成手机号或邮箱验证
- 登录控制台进入 API Keys 页面创建密钥
- 把 base_url 换成 https://api.modelbest.cn/v1（国际站 .ai），model 填 MiniCPM-V-4.7-1B 或 MiniCPM-V-4.7-35B-A3B
- 用 OpenAI SDK 直接调用，图片和视频以 base64 data URL 传入；要开深度思考就在请求里加 chat_template_kwargs.enable_thinking=true
risk: 限时免费没有公布截止日，随时可能恢复计费；国内站强制大陆手机号，海外用户要走国际站；免费期仍受平台速率限制，批量跑图或视频容易被限流；实测可用的第三方报道只有两篇，模型库价格要登录或读接口才看得到；官方不承诺 SLA，别把生产流量压在免费期上。
source_url: https://platform.modelbest.cn/models
source: ModelBest 开放平台模型广场（platform.modelbest.cn/models，2026-11-28 接口实读：MiniCPM-V-4.7-1B 与 MiniCPM-V-4.7-35B-A3B 均 is_free=true、input_pricing/output_pricing=0、context_window=256000、supports_anthropic=true）+ 官方门户首页（新用户注册送100积分）+ 赛博鸡蛋 jidan.si 与 AI优惠雷达 aipromonow.com（2026-11-26 两篇独立报道：免费范围、注册门槛与调用方式）
last_verified: '2026-11-28'
verified: true
draft: false
title_en: '[Global]ModelBest MiniCPM-V 4.7 vision APIs are free for a limited time: 1B and 35B-A3B at 0 credits, 256K context'
value_en: Two vision models at 0 credits for a limited time, plus 100 signup credits (no end date published)
highlight_en: Both MiniCPM-V-4.7-1B and 35B-A3B are flagged is_free in ModelBest's model catalogue, with input and output priced at 0 so calls spend no credits; text, image and video input, 256K context, and both OpenAI- and Anthropic-compatible endpoints
regions_en: '[Global] Callable from both the China site and the international site, no regional limit'
conditions_en: The China site requires a mainland Chinese phone number for the login code (email signup must bind a phone); the international site accepts email, Google or GitHub, and reports differ on whether it also asks for a phone. The free period has no published end date; only these two models are free, everything else spends credits.
risk_en: The free period has no published end date and can turn into paid pricing at any time (the vendor promises a week's notice); the China site needs a mainland phone number, so overseas users must use the international site; free tier is still rate-limited, so bulk image or video jobs can hit throttling; only two independent write-ups covered it so far, and the price table is visible only after login or through the API; no SLA, so do not run production traffic on it.
body_en: ModelBest, the cloud platform of Chinese model maker ModelBest (MiniCPM), has put both MiniCPM-V 4.7 vision models on limited-time free pricing. The 1.3B model suits screenshot reading and chart Q&A, while the 35B-A3B is the first MoE in the family (35.2B total parameters) and handles documents, OCR, multi-image and video. The catalogue returns is_free=true with input and output pricing at 0, so calls spend no credits; both models take text, images and video, 256K context, thinking mode, function calling and context caching, with OpenAI- and Anthropic-compatible protocols at api.modelbest.cn/v1 (China) and api.modelbest.ai/v1 (international).
steps_en:
- Sign up at platform.modelbest.cn (or platform.modelbest.ai outside China) and verify by phone or email
- Open the console, go to API Keys and create a key
- Set base_url to https://api.modelbest.cn/v1 (or .ai abroad) and model to MiniCPM-V-4.7-1B or MiniCPM-V-4.7-35B-A3B
- Call it with the OpenAI SDK, passing images and video as base64 data URLs; add chat_template_kwargs.enable_thinking=true to switch thinking mode on
source_en: 'ModelBest platform model catalogue (platform.modelbest.cn/models, read Nov 28, 2026 from the API: MiniCPM-V-4.7-1B and MiniCPM-V-4.7-35B-A3B both is_free=true, input_pricing/output_pricing=0, context_window=256000, supports_anthropic=true) plus the portal (100 signup credits) and two independent reports on Nov 26, 2026 (jidan.si, aipromonow.com)'
---
面壁智能在ModelBest开放平台把MiniCPM-V 4.7两款视觉模型设为限时免费：13亿参数的1B适合截图识别、图表问答，35B-A3B是该系列首个MoE（总参数352亿），更适合文档、OCR、多图与视频解析。模型库里is_free为true、输入输出单价都是0，调用不扣积分；支持文本/图片/视频输入、256K上下文、深度思考与函数调用，兼容OpenAI与Anthropic协议，国内站api.modelbest.cn/v1、国际站api.modelbest.ai/v1。
