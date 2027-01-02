"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#LifecyclePolicyErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_error_detail

LifecyclePolicyErrorDetails: TypeAlias = list[
    "capo_opensearchserverless.types.lifecycle_policy_error_detail.LifecyclePolicyErrorDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LifecyclePolicyErrorDetails:
    import capo_opensearchserverless.types.lifecycle_policy_error_detail

    out: LifecyclePolicyErrorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.lifecycle_policy_error_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
