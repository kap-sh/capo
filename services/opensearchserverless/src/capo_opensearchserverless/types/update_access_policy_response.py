"""Generated from Smithy shape ``com.amazonaws.opensearchserverless#UpdateAccessPolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearchserverless.types.access_policy_detail


class UpdateAccessPolicyResponse(TypedDict, closed=True):
    access_policy_detail: NotRequired[
        "capo_opensearchserverless.types.access_policy_detail.AccessPolicyDetail"
    ]
    """<p>Details about the updated access policy.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateAccessPolicyResponse:
    out: UpdateAccessPolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessPolicyDetail") is not None:
        import capo_opensearchserverless.types.access_policy_detail

        out["access_policy_detail"] = (
            capo_opensearchserverless.types.access_policy_detail._deserialize_aws_json_1_0(
                data["accessPolicyDetail"]
            )
        )
    return out
