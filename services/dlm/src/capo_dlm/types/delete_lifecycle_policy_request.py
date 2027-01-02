"""Generated from Smithy shape ``com.amazonaws.dlm#DeleteLifecyclePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.policy_id


class DeleteLifecyclePolicyRequest(TypedDict, closed=True):
    policy_id: "capo_dlm.types.policy_id.PolicyId"
    """<p>The identifier of the lifecycle policy.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteLifecyclePolicyRequest) -> dict:
    out: dict = {}
    return out
