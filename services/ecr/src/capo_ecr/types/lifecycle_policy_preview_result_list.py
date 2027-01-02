"""Generated from Smithy shape ``com.amazonaws.ecr#LifecyclePolicyPreviewResultList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.lifecycle_policy_preview_result

LifecyclePolicyPreviewResultList: TypeAlias = list[
    "capo_ecr.types.lifecycle_policy_preview_result.LifecyclePolicyPreviewResult"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> LifecyclePolicyPreviewResultList:
    import capo_ecr.types.lifecycle_policy_preview_result

    out: LifecyclePolicyPreviewResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ecr.types.lifecycle_policy_preview_result._deserialize_aws_json_1_1(
                item
            )
        )
    return out
