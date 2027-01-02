"""Generated from Smithy shape ``com.amazonaws.rum#DeleteResourcePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rum.types.policy_revision_id


class DeleteResourcePolicyResponse(TypedDict, closed=True):
    policy_revision_id: NotRequired[
        "capo_rum.types.policy_revision_id.PolicyRevisionId"
    ]
    """<p>The revision ID of the policy that was removed, if it had one.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeleteResourcePolicyResponse:
    out: DeleteResourcePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyRevisionId") is not None:
        out["policy_revision_id"] = data["PolicyRevisionId"]
    return out
