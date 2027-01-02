"""Generated from Smithy shape ``com.amazonaws.wafv2#ManagedRuleGroupVersions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wafv2.types.managed_rule_group_version

ManagedRuleGroupVersions: TypeAlias = list[
    "capo_wafv2.types.managed_rule_group_version.ManagedRuleGroupVersion"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ManagedRuleGroupVersions:
    import capo_wafv2.types.managed_rule_group_version

    out: ManagedRuleGroupVersions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wafv2.types.managed_rule_group_version._deserialize_aws_json_1_1(item)
        )
    return out
