"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#LifecyclePolicySummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_summary

LifecyclePolicySummaries: TypeAlias = list[
    "capo_opensearchserverless.types.lifecycle_policy_summary.LifecyclePolicySummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> LifecyclePolicySummaries:
    import capo_opensearchserverless.types.lifecycle_policy_summary

    out: LifecyclePolicySummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_opensearchserverless.types.lifecycle_policy_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
