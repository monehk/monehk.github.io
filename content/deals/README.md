# 条目源文件

Pages CMS 的「条目」表单保存在这里，一条一个文件 `<网址名>.md`。2026-12-07 起全部条目都导入到这里（一次性迁移，迁移脚本已删，见 git 历史）。
每次重建 scripts/md_deals.py 按文件覆盖 data/deals.json 里同 id 条目的表单字段，所以改条目就改这里的文件（手机走 CMS，批量走脚本改 md）。
表单外的键（domain、value_num、source、source_en、brand_en、verified）也写在文件里，CMS 保存时原样保留。
删掉文件不会删条目，过期条目照常进归档。
