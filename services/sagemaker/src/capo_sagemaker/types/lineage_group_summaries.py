"""Generated from Smithy shape ``com.amazonaws.sagemaker#LineageGroupSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.lineage_group_summary

LineageGroupSummaries: TypeAlias = list[
    "capo_sagemaker.types.lineage_group_summary.LineageGroupSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LineageGroupSummaries:
    import capo_sagemaker.types.lineage_group_summary

    out: LineageGroupSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.lineage_group_summary._deserialize_aws_json_1_1(item)
        )
    return out
