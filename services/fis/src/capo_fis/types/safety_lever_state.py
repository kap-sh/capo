"""Generated from Smithy shape ``com.amazonaws.fis#SafetyLeverState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.safety_lever_status
    import capo_fis.types.safety_lever_status_reason


class SafetyLeverState(TypedDict, closed=True):
    status: NotRequired["capo_fis.types.safety_lever_status.SafetyLeverStatus"]
    """<p> The state of the safety lever. </p>"""
    reason: NotRequired[
        "capo_fis.types.safety_lever_status_reason.SafetyLeverStatusReason"
    ]
    """<p> The reason for the state of the safety lever. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SafetyLeverState:
    out: SafetyLeverState = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_fis.types.safety_lever_status

        out["status"] = capo_fis.types.safety_lever_status._deserialize_json(
            data["status"]
        )
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    return out
