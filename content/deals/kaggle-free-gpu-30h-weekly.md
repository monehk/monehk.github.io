---
title: '[全球]Kaggle免费GPU：每周约30小时NVIDIA显卡，Notebook直接用'
url: kaggle-free-gpu-30h-weekly
category: ai
link: https://www.kaggle.com/docs/efficient-gpu-usage
domain: kaggle.com
brand: Kaggle
value: 每周约30小时免费GPU
value_num: 10
cost: 真正免费
value_tier: low
utility: false
backlogged: false
highlight: 只要一个邮箱注册的免费 Kaggle 账号，就能在 Notebook 里开 NVIDIA P100 / T4×2，每周配额约 30 小时，配额每周重置
regions: '[全球] 在线使用，无地区限制；中国大陆直连不稳，需要自备网络'
kyc_level: none
start: ''
end: ''
conditions: 免费 Kaggle 账号（邮箱注册，免绑卡）；每账号每周约 30 小时 GPU 配额、不可转让；GPU 仅 P100/T4 级，不是最新卡；国内直连不稳。
steps:
- 注册 Kaggle 账号（邮箱即可，无需绑卡）
- 新建 Notebook，在右侧 Session 设置里把 Accelerator 选为 GPU P100 或 T4×2
- 跑完立刻 Stop Session，别让交互会话空转到 60 分钟闲置上限
- 在个人资料页或 notebooks 页顶部查本周剩余 GPU 小时
risk: 30 小时是约数、官方明确「有时更多视资源而定」，高峰期可能更少；只有 P100/T4 级老卡，跑大模型不够；交互会话闲置 60 分钟即断，长任务要自己 checkpoint；免费层条款可能随时变化；国内直连 kaggle.com 经常打不开。
source_url: https://www.nodeseek.com/post-1066396-1
source: Kaggle 官方文档 Efficient GPU Usage Tips（2026-11-24 核验：NVIDIA P100、每周约 30 小时配额并每周重置、用量查看位置、闲置 60 分钟断线、commit 更费额度）+ NodeSeek post-1066396（2026-11：T4×2、每周 30 小时实测）
last_verified: '2026-12-03'
verified: true
draft: false
title_en: '[Global] Kaggle free GPU: about 30 hours of NVIDIA compute a week inside Notebooks'
value_en: About 30 hours of free GPU a week
highlight_en: A free Kaggle account registered with an email opens NVIDIA P100 or T4x2 sessions in Notebooks with a weekly quota of about 30 hours that resets every week
regions_en: '[Global] Used online with no regional limit, though direct access from mainland China is unreliable and needs a working network'
conditions_en: A free Kaggle account by email with no card; about 30 GPU hours a week per account that cannot be transferred; the GPUs are P100 or T4 class rather than the newest cards; direct access from mainland China is unreliable.
risk_en: The 30 hours is approximate and the page says it can be higher or lower with demand; only P100 and T4 class cards are offered, not enough for large models; interactive sessions drop after 60 idle minutes so long jobs need checkpoints; free tiers can change at any time; kaggle.com often fails to load directly from mainland China.
body_en: 'Kaggle''s official Efficient GPU Usage Tips page states that it provides free NVIDIA Tesla P100 GPUs, with T4x2 on some notebooks, under a per-week quota of about 30 hours that resets weekly and can be higher when resources allow. Usage is visible in the settings menu of the notebook editor, at the top of kaggle.com/notebooks, on your profile and in the session manager. The savings that matter: leave the GPU off unless the code uses it; an interactive session stays alive until the 60-minute idle timeout, so stopping it yourself can save up to an hour; batch commits run every cell from top to bottom and cost more quota, and an unfinished commit should be cancelled before another is started. An account needs only an email, with no card and no identity check.'
steps_en:
- Register a Kaggle account with an email address, no card required
- Open a notebook and set Accelerator to GPU P100 or T4x2 in the session options
- Stop the session as soon as the run ends instead of waiting for the 60-minute idle timeout
- Check remaining weekly GPU hours on your profile or at the top of the notebooks page
source_en: 'Kaggle official Efficient GPU Usage Tips documentation (verified 24 November 2026: NVIDIA P100, about 30 hours a week with weekly reset, where to check usage, 60-minute idle timeout, commits cost more) + NodeSeek post-1066396 (November 2026: T4x2 and 30 hours a week in practice)'
---
Kaggle 官方「Efficient GPU Usage Tips」文档写明：免费提供 NVIDIA Tesla P100 GPU（部分 Notebook 另有 T4×2），每账号每周配额约 30 小时，配额每周重置，资源宽松时可能更高。用量可以在 Notebook 编辑器的设置菜单、kaggle.com/notebooks 顶部、个人资料页与会话管理窗口三处查看。省钱要点：不用时关掉 GPU 开关；交互会话闲置 60 分钟才自动断开，跑完手动 Stop 能省最多 1 小时；commit 批处理会把代码从头跑到尾，比交互式更费额度，重复提交要先取消上一个。账号只要邮箱注册，不用绑卡也不用实名。
