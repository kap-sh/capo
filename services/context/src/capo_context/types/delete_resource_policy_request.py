"""Generated from Smithy shape ``com.amazonaws.context#DeleteResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.resource_policy_resource_arn
    import capo_context.types.revision_id


class DeleteResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn"
    )
    """<p>ARN of the agent context.</p>"""
    expected_revision_id: NotRequired["capo_context.types.revision_id.RevisionId"]
    """<p>The revision that you last read. The delete succeeds only if it matches the stored revision.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteResourcePolicyRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    if "expected_revision_id" in value:
        out["expectedRevisionId"] = value["expected_revision_id"]
    return out


def deserialize_cbor(data: dict) -> DeleteResourcePolicyRequest:
    out: DeleteResourcePolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("expectedRevisionId") is not None:
        out["expected_revision_id"] = data["expectedRevisionId"]
    return out
