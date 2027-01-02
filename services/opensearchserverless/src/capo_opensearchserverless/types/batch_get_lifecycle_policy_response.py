"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#BatchGetLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_details
    import capo_opensearchserverless.types.lifecycle_policy_error_details


class BatchGetLifecyclePolicyResponse(TypedDict, closed=True):
    lifecycle_policy_details: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_details.LifecyclePolicyDetails"
    ]
    """<p>A list of lifecycle policies matched to the input policy name and policy type.</p>"""
    lifecycle_policy_error_details: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_error_details.LifecyclePolicyErrorDetails"
    ]
    """<p>A list of lifecycle policy names and policy types for which retrieval failed.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BatchGetLifecyclePolicyResponse:
    out: BatchGetLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecyclePolicyDetails") is not None:
        import capo_opensearchserverless.types.lifecycle_policy_details

        out["lifecycle_policy_details"] = (
            capo_opensearchserverless.types.lifecycle_policy_details._deserialize_aws_json_1_0(
                data["lifecyclePolicyDetails"]
            )
        )
    if data.get("lifecyclePolicyErrorDetails") is not None:
        import capo_opensearchserverless.types.lifecycle_policy_error_details

        out["lifecycle_policy_error_details"] = (
            capo_opensearchserverless.types.lifecycle_policy_error_details._deserialize_aws_json_1_0(
                data["lifecyclePolicyErrorDetails"]
            )
        )
    return out
