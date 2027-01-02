"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#EffectiveLifecyclePolicyDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.effective_lifecycle_policy_detail

EffectiveLifecyclePolicyDetails: TypeAlias = list[
    "capo_opensearchserverless.types.effective_lifecycle_policy_detail.EffectiveLifecyclePolicyDetail"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> EffectiveLifecyclePolicyDetails:
    import capo_opensearchserverless.types.effective_lifecycle_policy_detail

    out: EffectiveLifecyclePolicyDetails = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.effective_lifecycle_policy_detail._deserialize_aws_json_1_0(
                item
            )
        )
    return out
