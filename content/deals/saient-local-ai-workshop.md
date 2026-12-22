---
title: '[全球]Saient本地AI工作台：桌面跑对话/编程Agent/生图/生视频/LoRA，免账号'
url: saient-local-ai-workshop
category: software
link: https://saient.co.uk/
domain: saient.co.uk
brand: Saient
value: 完全免费（本地不限次）
value_num: 0
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: Windows／Linux 桌面端：GGUF 对话、带终端的本地编程 Agent、SDXL 生图、Wan／CogVideoX 生视频、Kokoro 配音与 LoRA 训练全在本地跑；Android 端只有对话、SDXL-Lightning 生图与离线剪辑，暂无 Wan 生视频
regions: '[全球] 桌面版 Windows／Linux；手机版 Android（Google Play）；全部本地推理，免账号免 Key'
kyc_level: none
identity_requirement: none
residency_requirement: none
phone_requirement: none
funding_requirement: none
platform_requirement:
- android
- windows
- linux
geo_restriction:
- GLOBAL
start: ''
end: ''
conditions: 桌面版支持 Windows 与 Linux（2.0 为 Linux beta）；Android 为 Google Play 免费安装；本地推理免账号、免 API Key；需自备 GGUF／SDXL 等模型并按内存与显存选规格；视频生成与 LoRA 训练对显卡要求高；手机版无 Wan 生视频。
steps:
- 到 saient.co.uk 下载对应安装包（Windows 安装器、Linux deb／AppImage）或从 Google Play 装 Android 版
- 首次启动按指引下载模型（对话用 GGUF，生图用 SDXL）
- 桌面端可切到 Agent 用自然语言改项目文件、生视频或训练 LoRA；手机端用对话、生图与视频剪辑
- 导出前确认显存与存储够用，长任务别中途关窗口
risk: 桌面 2.0 仍是 beta，节点工作流与内绘可能不稳；生视频与 LoRA 训练吃显存，低配机器跑不动；模型要自己下载，许可各不相同；手机版没有 Wan 生视频，只能剪辑已有素材；开源仓库与二进制分发条款要分开看。
source: Saient 官方网站与 Android 页面
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Saient local AI workshop: chat, coding agent, image, video and LoRA on your machine'
value_en: Free (local)
highlight_en: 'Windows/Linux desktop: local GGUF chat, a coding agent with a terminal, SDXL images, Wan/CogVideoX video, Kokoro voice and LoRA training all run locally. The Android app has chat, SDXL-Lightning images and offline editing, with no Wan video yet.'
regions_en: '[Global] Desktop on Windows and Linux; Android via Google Play; all local inference with no account or key'
conditions_en: Desktop supports Windows and Linux (2.0 is a Linux beta); Android installs free from Google Play; local inference needs no account or API key; bring your own GGUF and SDXL models sized to your RAM and VRAM; video generation and LoRA training need a strong GPU; the phone app has no Wan video.
risk_en: Desktop 2.0 is still beta, so node workflows and inpainting may be unstable. Video generation and LoRA training need a lot of VRAM and low-end machines cannot run them. You download models yourself and their licences differ. The phone app has no Wan video and only edits existing media. Open-source repo terms and binary distribution terms should be read separately.
body_en: Saient is a local AI desktop app built with Tauri and Svelte; local inference needs no account, licence or cloud key. The desktop build (Linux/Windows, stable 1.0.24 plus a 2.0 beta) includes local GGUF chat that renders live HTML artifacts, a coding agent with a PTY terminal and a read/ls/write/edit/bash tool loop, SDXL text-to-image with 2.0 inpainting, Wan2.1/2.2 and CogVideoX text- and image-to-video, Moondream2 visual Q&A, Kokoro British and American voices, SDXL LoRA training and merging, and 2.0 beta native node workflows. The Android app (uk.co.saient.app) offers local GGUF chat, SDXL-Lightning 4/8-step images and an offline editor that exports 720p/1080p MP4; the official page says the current Android release does not generate Wan video.
steps_en:
- Download the installer for Windows or the deb/AppImage for Linux at saient.co.uk, or install the Android app from Google Play
- On first launch, download models as prompted (GGUF for chat, SDXL for images)
- On desktop, switch to the agent to edit project files, generate video or train a LoRA; on phone use chat, images and the video editor
- Check VRAM and storage before exporting, and keep the window open during long jobs
source_en: Saient official site and Android page
---
Saient 是 Tauri＋Svelte 的本地 AI 桌面应用，本地推理不需要账号、许可或云端 Key。桌面端（Linux／Windows，1.0.24 稳定版＋2.0 beta）含：本地 GGUF 对话并实时渲染 HTML 产物、带 PTY 终端与读写改命令工具循环的编程 Agent、SDXL 文生图与 2.0 内绘、Wan2.1/2.2 与 CogVideoX 文生／图生视频、Moondream2 视觉问答、Kokoro 英式／美式配音、SDXL LoRA 训练与合并，2.0 beta 另有原生节点工作流。Android 版（uk.co.saient.app）是本地 GGUF 对话、SDXL-Lightning 4／8 步生图、离线素材剪辑导出 720p／1080p MP4，官方明确当前版本不提供 Wan 生视频。
