"""Generated from Smithy shape ``com.amazonaws.dlm#CreateLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.policy_id


class CreateLifecyclePolicyResponse(TypedDict, closed=True):
    policy_id: NotRequired["capo_dlm.types.policy_id.PolicyId"]
    """<p>The identifier of the lifecycle policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateLifecyclePolicyResponse:
    out: CreateLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    return out
