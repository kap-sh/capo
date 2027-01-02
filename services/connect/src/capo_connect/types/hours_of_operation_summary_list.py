"""Generated from Smithy shape ``com.amazonaws.connect#HoursOfOperationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.hours_of_operation_summary

HoursOfOperationSummaryList: TypeAlias = list[
    "capo_connect.types.hours_of_operation_summary.HoursOfOperationSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HoursOfOperationSummaryList:
    import capo_connect.types.hours_of_operation_summary

    out: HoursOfOperationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.hours_of_operation_summary._deserialize_json(item)
        )
    return out
