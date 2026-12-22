---
title: '[中国区]小红书Dots开放平台：dots3-note-prev模型免费调用（512K上下文，暂不收费）'
url: dots-studio-dots3-note-free-api
category: ai
link: https://dots.ai/platform
domain: dots.ai
brand: Dots Studio
value: 预览期免费（官方定价$0.14/百万输入、$0.28/百万输出）
value_num: 10
cost: 免费试用
value_tier: low
utility: false
backlogged: false
highlight: 小红书Dots开放平台的dots3-note-prev（约280B MoE、激活约16B、512K上下文，支持文本/图片/视频/音频输入）官方标注「当前免费体验，暂不收费」；小红书扫码或+86手机号登录建Key即用，兼容OpenAI与Anthropic格式，单Key限流60 RPM／150万TPM
regions: '[中国区] Dots开放平台（dots.ai/platform），小红书账号或+86手机号'
kyc_level: none
identity_requirement: phone
residency_requirement: none
phone_requirement: specific_country
funding_requirement: none
platform_requirement:
- web
geo_restriction:
- CN
start: ''
end: ''
conditions: 需小红书账号扫码或+86手机号登录；每账号自建API Key；免费为预览期政策，恢复收费前会公告；单Key限流较紧，高并发易429。
steps:
- 访问 dots.ai/platform，用小红书扫码或手机号登录
- 左侧「API Keys」新建密钥并立即保存（只完整显示一次）
- Base URL 填 note3-prev-api.askdiandian.com/v1，模型名 dots3-note-prev
- '请求头用 api-key: <你的Key>，按OpenAI或Anthropic格式发请求'
risk: 社区反馈人多时响应很慢，不适合实时或生产任务；认证头是api-key、不少客户端要手改成自定义头；免费只是预览期政策，随时可能恢复收费；限流按单Key算，多Key不叠加总额。
source_url: https://dots.ai/platform/docs
source: Dots开放平台定价页（官方原文「当前免费体验，暂不收费。恢复收费前将通过官网及API页面提前告知」，经模真真2026-11-06、猫猫2026-11-02、AI羊毛情报站2026-11-04 核实复述）+ ITIMO创新库（2026-11-02）
last_verified: '2026-11-30'
verified: true
draft: false
title_en: '[China] Xiaohongshu Dots platform: dots3-note-prev model free to call (512K context, no charge for now)'
value_en: Free in preview (list price $0.14 per million input, $0.28 per million output)
highlight_en: Xiaohongshu's Dots platform lists dots3-note-prev, a roughly 280B MoE with 16B active parameters and a 512K context that takes text, image, video and audio input, as free during its preview. Sign in with Xiaohongshu or a +86 number, create a key, and call it in OpenAI or Anthropic format at 60 RPM and 1.5 million TPM per key.
regions_en: '[China] Dots platform (dots.ai/platform), Xiaohongshu account or +86 number'
conditions_en: Sign in with a Xiaohongshu account or a +86 phone number; create your own API key per account; the free period is a preview policy and can end with notice; per-key rate limits are tight and bursts hit 429.
risk_en: Users report slow responses when traffic is high, so it is unsuited to real-time or production work; the api-key header has to be set manually in many clients; free is only a preview policy and can end at any time; limits are per key and do not add up across keys.
body_en: 'Xiaohongshu''s Dots Studio gives away calls to its dots-note model on its own platform: sign in, create an API key and call dots3-note-prev in OpenAI or Anthropic format. It has a 512K context and multimodal input, and the documentation prices it at $0.14 per million input and $0.28 per million output while stating that it is free during the preview and that any return to paid use will be announced on the site and API pages. The base URL is https://note3-prev-api.askdiandian.com/v1, the auth header is api-key rather than a bearer token, and the default limit is 60 requests and 1.5 million tokens a minute per key.'
steps_en:
- Open dots.ai/platform and sign in with Xiaohongshu or a phone number
- Create a key under API Keys and save it immediately; it is shown once
- Set the base URL to note3-prev-api.askdiandian.com/v1 and the model to dots3-note-prev
- Send the request with an api-key header, in OpenAI or Anthropic format
source_en: 'Dots platform pricing page (official wording: free trial for now, no charge; any change announced on the site and API pages, relayed and verified by Mozhenzhen on 6 November 2026, Lanmao on 2 November 2026 and AI Yangmao on 4 November 2026) + ITIMO (2 November 2026)'
brand_en: Dots Studio
---
小红书Dots Studio的dots-note模型在自家开放平台免费开：登录后建API Key就能按OpenAI或Anthropic格式调用dots3-note-prev，512K上下文、多模态输入，官方文档标价$0.14/百万输入、$0.28/百万输出，同时注明「当前免费体验，暂不收费，恢复收费前将通过官网及API页面提前告知」。Base URL为 https://note3-prev-api.askdiandian.com/v1，认证头是 api-key（不是Authorization: Bearer），单Key默认60次/分钟、150万Tokens/分钟。
