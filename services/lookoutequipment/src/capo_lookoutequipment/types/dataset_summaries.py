"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#DatasetSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lookoutequipment.types.dataset_summary

DatasetSummaries: TypeAlias = list[
    "capo_lookoutequipment.types.dataset_summary.DatasetSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DatasetSummaries:
    import capo_lookoutequipment.types.dataset_summary

    out: DatasetSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lookoutequipment.types.dataset_summary._deserialize_aws_json_1_0(item)
        )
    return out
