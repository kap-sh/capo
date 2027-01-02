"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#CreateLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.lifecycle_policy_detail


class CreateLifecyclePolicyResponse(TypedDict, closed=True):
    lifecycle_policy_detail: NotRequired[
        "capo_opensearchserverless.types.lifecycle_policy_detail.LifecyclePolicyDetail"
    ]
    """<p>Details about the created lifecycle policy.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateLifecyclePolicyResponse:
    out: CreateLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("lifecyclePolicyDetail") is not None:
        import capo_opensearchserverless.types.lifecycle_policy_detail

        out["lifecycle_policy_detail"] = (
            capo_opensearchserverless.types.lifecycle_policy_detail._deserialize_aws_json_1_0(
                data["lifecyclePolicyDetail"]
            )
        )
    return out
