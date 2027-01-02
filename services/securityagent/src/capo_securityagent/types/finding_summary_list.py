"""Generated from Smithy shape ``com.amazonaws.securityagent#FindingSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.finding_summary

FindingSummaryList: TypeAlias = list[
    "capo_securityagent.types.finding_summary.FindingSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FindingSummaryList:
    import capo_securityagent.types.finding_summary

    out: FindingSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityagent.types.finding_summary._deserialize_json(item))
    return out
