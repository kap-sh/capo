"""Generated from Smithy shape ``com.amazonaws.context#PutResourcePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.resource_policy
    import capo_context.types.resource_policy_resource_arn
    import capo_context.types.revision_id


class PutResourcePolicyRequest(TypedDict, closed=True):
    resource_arn: (
        "capo_context.types.resource_policy_resource_arn.ResourcePolicyResourceArn"
    )
    """<p>ARN of the agent context to attach the policy to.</p>"""
    policy: "capo_context.types.resource_policy.ResourcePolicy"
    """<p>The resource-based policy document.</p>"""
    expected_revision_id: NotRequired["capo_context.types.revision_id.RevisionId"]
    """<p>The revision that you last read. The write succeeds only if it matches the stored revision.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutResourcePolicyRequest) -> dict:
    out: dict = {}
    out["resourceArn"] = value["resource_arn"]
    out["policy"] = value["policy"]
    if "expected_revision_id" in value:
        out["expectedRevisionId"] = value["expected_revision_id"]
    return out


def deserialize_cbor(data: dict) -> PutResourcePolicyRequest:
    out: PutResourcePolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("policy") is not None:
        out["policy"] = data["policy"]
    else:
        out["policy"] = ""
    if data.get("expectedRevisionId") is not None:
        out["expected_revision_id"] = data["expectedRevisionId"]
    return out
