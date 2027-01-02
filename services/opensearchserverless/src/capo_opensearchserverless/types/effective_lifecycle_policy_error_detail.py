"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#EffectiveLifecyclePolicyErrorDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_type
    import capo_opensearchserverless.types.resource


class EffectiveLifecyclePolicyErrorDetail(TypedDict, closed=True):
    type: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_type.LifecyclePolicyType"
    ]
    """<p>The type of lifecycle policy.</p>"""
    resource: NotRequired["capo_opensearchserverless.types.resource.Resource"]
    """<p>The name of OpenSearch Serverless index resource.</p>"""
    error_message: NotRequired["str"]
    """<p>A description of the error. For example, <code>The specified Index resource is not found</code>.</p>"""
    error_code: NotRequired["str"]
    """<p>The error code for the request.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> EffectiveLifecyclePolicyErrorDetail:
    out: EffectiveLifecyclePolicyErrorDetail = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        out["type"] = data["type"]
    if data.get("resource") is not None:
        out["resource"] = data["resource"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    return out
