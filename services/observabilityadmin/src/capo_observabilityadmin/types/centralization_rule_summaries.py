"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#CentralizationRuleSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_observabilityadmin.types.centralization_rule_summary

CentralizationRuleSummaries: TypeAlias = list[
    "capo_observabilityadmin.types.centralization_rule_summary.CentralizationRuleSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CentralizationRuleSummaries:
    import capo_observabilityadmin.types.centralization_rule_summary

    out: CentralizationRuleSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_observabilityadmin.types.centralization_rule_summary._deserialize_json(
                item
            )
        )
    return out
