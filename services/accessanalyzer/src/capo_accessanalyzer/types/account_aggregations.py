"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#AccountAggregations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.finding_aggregation_account_details

AccountAggregations: TypeAlias = list[
    "capo_accessanalyzer.types.finding_aggregation_account_details.FindingAggregationAccountDetails"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AccountAggregations:
    import capo_accessanalyzer.types.finding_aggregation_account_details

    out: AccountAggregations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.finding_aggregation_account_details._deserialize_json(
                item
            )
        )
    return out
