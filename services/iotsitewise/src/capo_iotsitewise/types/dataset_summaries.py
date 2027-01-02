"""Generated from Smithy shape ``com.amazonaws.iotsitewise#DatasetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotsitewise.types.dataset_summary

DatasetSummaries: TypeAlias = list[
    "capo_iotsitewise.types.dataset_summary.DatasetSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DatasetSummaries:
    import capo_iotsitewise.types.dataset_summary

    out: DatasetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iotsitewise.types.dataset_summary._deserialize_json(item))
    return out
