"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#CheckSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_trustedadvisor.types.check_summary

CheckSummaryList: TypeAlias = list[
    "capo_trustedadvisor.types.check_summary.CheckSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> CheckSummaryList:
    import capo_trustedadvisor.types.check_summary

    out: CheckSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_trustedadvisor.types.check_summary._deserialize_json(item))
    return out
