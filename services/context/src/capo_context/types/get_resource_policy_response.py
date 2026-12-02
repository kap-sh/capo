"""Generated from Smithy shape ``com.amazonaws.context#GetResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.resource_policy
    import capo_context.types.resource_policy_resource_arn
    import capo_context.types.revision_id


class GetResourcePolicyResponse(TypedDict, closed=True):
    resource_arn: (
        "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn"
    )
    """<p>ARN of the agent context.</p>"""
    policy: "capo_context.types.resource_policy.ResourcePolicy"
    """<p>The resource-based policy document.</p>"""
    revision_id: "capo_context.types.revision_id.RevisionId"
    """<p>Current revision. Pass it to PutResourcePolicy or DeleteResourcePolicy as <code>expectedRevisionId</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetResourcePolicyResponse) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["policy"] = value["policy"]
    out["revisionId"] = value["revision_id"]
    return out


def deserialize_cbor(data: dict) -> GetResourcePolicyResponse:
    out: GetResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    else:
        out["policy"] = ""
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    else:
        out["revision_id"] = ""
    return out
