"""Generated from Smithy shape ``com.amazonaws.dlm#GetLifecyclePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.lifecycle_policy


class GetLifecyclePolicyResponse(TypedDict, closed=True):
    policy: NotRequired["capo_dlm.types.lifecycle_policy.LifecyclePolicy"]
    """<p>Detailed information about the lifecycle policy.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetLifecyclePolicyResponse:
    out: GetLifecyclePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("Policy") is not None:
        import capo_dlm.types.lifecycle_policy

        out["policy"] = capo_dlm.types.lifecycle_policy._deserialize_json(
            data["Policy"]
        )
    return out
