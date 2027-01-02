"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#BatchGetEffectiveLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.effective_lifecycle_policy_details
    import capo_opensearchserverless.types.effective_lifecycle_policy_error_details


class BatchGetEffectiveLifecyclePolicyResponse(TypedDict, closed=True):
    effective_lifecycle_policy_details: NotRequired[
        "capo_opensearchserverless.types.effective_lifecycle_policy_details.EffectiveLifecyclePolicyDetails"
    ]
    """<p>A list of lifecycle policies applied to the OpenSearch Serverless indexes.</p>"""
    effective_lifecycle_policy_error_details: NotRequired[
        "capo_opensearchserverless.types.effective_lifecycle_policy_error_details.EffectiveLifecyclePolicyErrorDetails"
    ]
    """<p>A list of resources for which retrieval failed.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchGetEffectiveLifecyclePolicyResponse:
    out: BatchGetEffectiveLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("effectiveLifecyclePolicyDetails") is not None:
        import capo_opensearchserverless.types.effective_lifecycle_policy_details

        out["effective_lifecycle_policy_details"] = (
            capo_opensearchserverless.types.effective_lifecycle_policy_details._deserialize_aws_json_1_0(
                data["effectiveLifecyclePolicyDetails"]
            )
        )
    if data.get("effectiveLifecyclePolicyErrorDetails") is not None:
        import capo_opensearchserverless.types.effective_lifecycle_policy_error_details

        out["effective_lifecycle_policy_error_details"] = (
            capo_opensearchserverless.types.effective_lifecycle_policy_error_details._deserialize_aws_json_1_0(
                data["effectiveLifecyclePolicyErrorDetails"]
            )
        )
    return out
