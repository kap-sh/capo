"""Generated from Smithy shape ``com.amazonaws.amp#RuleGroupsNamespaceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amp.types.rule_groups_namespace_summary

RuleGroupsNamespaceSummaryList: TypeAlias = list[
    "capo_amp.types.rule_groups_namespace_summary.RuleGroupsNamespaceSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RuleGroupsNamespaceSummaryList:
    import capo_amp.types.rule_groups_namespace_summary

    out: RuleGroupsNamespaceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amp.types.rule_groups_namespace_summary._deserialize_json(item))
    return out
