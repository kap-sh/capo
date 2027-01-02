"""Generated from Smithy shape ``com.amazonaws.sagemaker#InstancePoolSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.instance_pool_summary

InstancePoolSummaryList: TypeAlias = list[
    "capo_sagemaker.types.instance_pool_summary.InstancePoolSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstancePoolSummaryList:
    import capo_sagemaker.types.instance_pool_summary

    out: InstancePoolSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker.types.instance_pool_summary._deserialize_aws_json_1_1(item)
        )
    return out
