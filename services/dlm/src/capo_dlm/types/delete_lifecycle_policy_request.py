"""Generated from Smithy shape ``com.amazonaws.dlm#DeleteLifecyclePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.policy_id


class DeleteLifecyclePolicyRequest(TypedDict, closed=True):
    policy_id: "capo_dlm.types.policy_id.PolicyId"
    """<p>The identifier of the lifecycle policy.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLifecyclePolicyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLifecyclePolicyRequest:
    out: DeleteLifecyclePolicyRequest = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    else:
        out["policy_id"] = ""
    return out
