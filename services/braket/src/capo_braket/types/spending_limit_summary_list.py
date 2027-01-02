"""Generated from Smithy shape ``com.amazonaws.braket#SpendingLimitSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.spending_limit_summary

SpendingLimitSummaryList: TypeAlias = list[
    "capo_braket.types.spending_limit_summary.SpendingLimitSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SpendingLimitSummaryList:
    import capo_braket.types.spending_limit_summary

    out: SpendingLimitSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_braket.types.spending_limit_summary._deserialize_json(item))
    return out
