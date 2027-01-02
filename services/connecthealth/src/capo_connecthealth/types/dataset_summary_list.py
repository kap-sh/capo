"""Generated from Smithy shape ``com.amazonaws.connecthealth#DatasetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.dataset_summary

DatasetSummaryList: TypeAlias = list[
    "capo_connecthealth.types.dataset_summary.DatasetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatasetSummaryList:
    import capo_connecthealth.types.dataset_summary

    out: DatasetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connecthealth.types.dataset_summary._deserialize_json(item))
    return out
