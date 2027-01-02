"""Generated from Smithy shape ``com.amazonaws.securityhub#WafExcludedRuleList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.waf_excluded_rule

WafExcludedRuleList: TypeAlias = list[
    "capo_securityhub.types.waf_excluded_rule.WafExcludedRule"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WafExcludedRuleList) -> list:
    import capo_securityhub.types.waf_excluded_rule

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.waf_excluded_rule._serialize_json(item))
    return out


def _deserialize_json(data: list) -> WafExcludedRuleList:
    import capo_securityhub.types.waf_excluded_rule

    out: WafExcludedRuleList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.waf_excluded_rule._deserialize_json(item))
    return out
