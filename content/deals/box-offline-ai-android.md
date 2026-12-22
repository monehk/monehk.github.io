---
title: '[全球]Box离线AI套件：1,073星安卓全本地工具箱，文生图/抠图/翻译/RAG全离线（Apache-2.0）'
url: box-offline-ai-android
category: software
link: https://github.com/jegly/Box
domain: github.com
brand: Box
value: 免费开源（Apache-2.0）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Google AI Edge Gallery 的安全加固分支：本地跑 llama.cpp/LiteRT/GGUF 大模型，还能文生图、离线音乐、U²-Net 抠图、超分、语音翻译、文档 RAG 与 MCP Server，免 API Key、模型下载后纯离线
regions: '[全球] 仅 Android；GitHub Releases 或 Obtainium 装 Main / Custom ROM APK，大模型要 6–8GB 以上内存'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- android
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 仅 Android；从 GitHub Releases 或 Obtainium 装 APK（原厂系统选 Main，LineageOS/GrapheneOS/CalyxOS 选 custom-rom-support）；大模型与文生图要 6–8GB 以上可用内存与足够存储；无 iOS/桌面版；侧载需允许未知来源安装。
steps:
- 到 GitHub Releases 下载最新版 APK：原厂系统选 Main，LineageOS/GrapheneOS/CalyxOS 选 custom-rom-support
- 也可以装 Obtainium，粘贴 https://github.com/jegly/Box 后按 Main 或 custom-rom-support 过滤安装
- 打开 App 在模型库下载 LLM 或文生图模型，大模型先看内存要求
- 在设置里开生物识别锁；需要接外部工具时再启用 MCP Server
risk: 非 Google 官方产品，虽基于 AI Edge Gallery，可信度仍要自己判断；大模型与文生图吃内存和散热，中端机容易降频；入口以 GitHub 仓库为准；侧载 APK 需自行核对签名与来源；不含任何云端额度。
source: GitHub jegly/Box（2026-12-03 实读：1,073 Stars、79 forks、v3.5.8、LICENSE 为 Apache-2.0、基于 Google AI Edge Gallery 的安全加固分支、Main 与 custom-rom-support 双 APK、Obtainium 安装、U²-Net 内置抠图、文生图与 MCP Server 等能力）
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Box: 1,073-star offline AI suite for Android with image generation, cut-outs, RAG and MCP (Apache-2.0)'
value_en: Free (Apache-2.0)
highlight_en: 'A security-hardened fork of Google AI Edge Gallery: run llama.cpp, LiteRT and GGUF models locally, plus text-to-image, offline music, U2-Net cut-outs, upscaling, speech translation, document RAG and an MCP server, with no API key and full offline use'
regions_en: '[Global] Android only; install the Main or Custom ROM APK from GitHub Releases or Obtainium, and large models need 6-8GB of RAM or more'
conditions_en: Android only; install the APK from GitHub Releases or Obtainium (Main for stock Android, custom-rom-support for LineageOS, GrapheneOS and CalyxOS); large models and image generation need 6-8GB of free RAM and enough storage; no iOS or desktop build; sideloading requires allowing unknown sources.
risk_en: It is not an official Google product, so judge its trustworthiness yourself despite the AI Edge Gallery base. Large models and image generation tax RAM and cooling, and mid-range phones throttle. Use the GitHub repository as the entry point. Check the signature and source of any sideloaded APK. No cloud credits are included.
body_en: 'Box is an Android local AI suite maintained by jegly: 1,073 stars, latest v3.5.8, Apache-2.0, and a security-hardened fork of Google AI Edge Gallery (not an official Google product). GitHub Releases ships two APKs, Main for stock Android and custom-rom-support for LineageOS, GrapheneOS and CalyxOS, and Obtainium can track updates. It runs local models through llama.cpp, LiteRT and GGUF import with Snapdragon NPU, Tensor G5/G6 and MediaTek acceleration, and adds text-to-image (Bonsai Image 4B, FLUX.2 klein, Z-Image Turbo), offline music and sound, built-in U2-Net background removal, upscaling and photo erase, face recognition, speech translation and voice input, multilingual TTS, document analysis and RAG, and an MCP server. No account or API key is needed and models run offline once downloaded; chat history is encrypted with SQLCipher behind an optional biometric lock. The author says the app has passed 50,000 downloads.'
steps_en:
- 'Download the latest APK from GitHub Releases: Main for stock Android, custom-rom-support for LineageOS, GrapheneOS or CalyxOS'
- Or install Obtainium, paste https://github.com/jegly/Box and filter for Main or custom-rom-support
- Open the app and download an LLM or image model from its library, checking the RAM requirement first
- Turn on the biometric lock in settings, and enable the MCP server only when you want to connect external tools
source_en: GitHub jegly/Box read on 3 Dec 2026 (1,073 stars, 79 forks, v3.5.8, LICENSE is Apache-2.0, a security-hardened fork of Google AI Edge Gallery, Main and custom-rom-support APKs, Obtainium install, built-in U2-Net cut-outs, text-to-image and MCP server)
---
Box 是 jegly 维护的 Android 本地 AI 套件，1,073 Stars、最新 v3.5.8、Apache-2.0，基于 Google AI Edge Gallery 做的安全加固分支（非 Google 官方产品）。GitHub Releases 直接给 Main（原厂系统）与 custom-rom-support（LineageOS、GrapheneOS、CalyxOS）两个 APK，也能用 Obtainium 订阅更新。能力覆盖本地大模型（llama.cpp、LiteRT、GGUF 导入，Snapdragon NPU 与 Tensor G5/G6、MediaTek 加速）、文生图（Bonsai Image 4B、FLUX.2 klein、Z-Image Turbo）、离线音乐与音效、U²-Net 离线抠图、超分与照片擦除、人脸识别、语音翻译与语音输入、多语言 TTS、文档分析与 RAG、MCP Server。全程不要账号与 API Key，模型下载后断网可用；聊天记录用 SQLCipher 加密，可开生物识别锁。作者称累计下载已过 5 万。
