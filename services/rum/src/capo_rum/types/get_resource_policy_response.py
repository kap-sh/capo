"""Generated from Smithy shape ``com.amazonaws.rum#GetResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.policy_revision_id


class GetResourcePolicyResponse(TypedDict, closed=True):
    policy_document: NotRequired["str"]
    """<p>The JSON policy document that you requested.</p>"""
    policy_revision_id: NotRequired[
        "capo_rum.types.policy_revision_id.PolicyRevisionId"
    ]
    """<p>The revision ID information for this version of the policy document that you requested.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetResourcePolicyResponse:
    out: GetResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyDocument") is not None:
        out["policy_document"] = data["PolicyDocument"]
    if data.get("PolicyRevisionId") is not None:
        out["policy_revision_id"] = data["PolicyRevisionId"]
    return out
