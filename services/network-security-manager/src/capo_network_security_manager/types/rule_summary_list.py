"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#RuleSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.rule_summary

RuleSummaryList: TypeAlias = list[
    "capo_network_security_manager.types.rule_summary.RuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RuleSummaryList:
    import capo_network_security_manager.types.rule_summary

    out: RuleSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_network_security_manager.types.rule_summary._deserialize_json(item)
        )
    return out
