"""implied_kyc 地区判断回归测试（2026-12-08 审计：GLOBAL 排除别国仍算大陆可参与）。

用法：python3 scripts/test_implied_kyc.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from eligibility import implied_kyc  # noqa: E402

# geo_restriction → 本地证件类条目应推出的 kyc_level
CASES = [
    (["GLOBAL"], "cn_ok"),
    (["GLOBAL", "-US"], "cn_ok"),
    (["GLOBAL", "-US", "-RU"], "cn_ok"),
    (["GLOBAL", "-CN"], "foreign_only"),
    (["CN"], "cn_ok"),
    (["CN", "US"], "cn_ok"),
    (["US"], "foreign_only"),
    (["US", "GB"], "foreign_only"),
    (["GLOBAL", "CN"], "cn_ok"),
    (["GLOBAL", "US"], "foreign_only"),
    (["EEA"], "foreign_only"),
    ([], "cn_ok"),
]


def main() -> int:
    bad = 0
    for geo, want in CASES:
        got = implied_kyc({"identity_requirement": "local_id", "geo_restriction": geo})
        if got != want:
            bad += 1
            print(f"✗ {geo}: 得到 {got}，应为 {want}")
    print(f"implied_kyc：{len(CASES) - bad}/{len(CASES)} 通过")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
