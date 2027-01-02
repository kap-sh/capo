"""Generated from Smithy shape ``com.amazonaws.rum#PutResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.policy_revision_id


class PutResourcePolicyResponse(TypedDict, closed=True):
    policy_document: NotRequired["str"]
    """<p>The JSON policy document that you specified.</p>"""
    policy_revision_id: NotRequired[
        "capo_rum.types.policy_revision_id.PolicyRevisionId"
    ]
    """<p>The policy revision ID information that you specified.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutResourcePolicyResponse:
    out: PutResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    if data.get("PolicyRevisionId") is not None:
        out["policy_revision_id"] = data["PolicyRevisionId"]
    return out
