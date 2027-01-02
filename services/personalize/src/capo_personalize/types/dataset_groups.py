"""Generated from Smithy shape ``com.amazonaws.personalize#DatasetGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_personalize.types.dataset_group_summary

DatasetGroups: TypeAlias = list[
    "capo_personalize.types.dataset_group_summary.DatasetGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DatasetGroups:
    import capo_personalize.types.dataset_group_summary

    out: DatasetGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_personalize.types.dataset_group_summary._deserialize_aws_json_1_1(item)
        )
    return out
