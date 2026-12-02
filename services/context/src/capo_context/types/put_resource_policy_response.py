"""Generated from Smithy shape ``com.amazonaws.context#PutResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.resource_policy_resource_arn
    import capo_context.types.revision_id


class PutResourcePolicyResponse(TypedDict, closed=True):
    resource_arn: (
        "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn"
    )
    """<p>ARN of the agent context.</p>"""
    revision_id: "capo_context.types.revision_id.RevisionId"
    """<p>Revision of the stored policy after this call.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutResourcePolicyResponse) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["revisionId"] = value["revision_id"]
    return out


def deserialize_cbor(data: dict) -> PutResourcePolicyResponse:
    out: PutResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("revisionId") is not None:
        out["revision_id"] = data["revisionId"]
    else:
        out["revision_id"] = ""
    return out
