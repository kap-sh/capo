"""Generated from Smithy shape ``com.amazonaws.fis#UpdateSafetyLeverStateRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_fis.types.safety_lever_id
    import capo_fis.types.update_safety_lever_state_input


class UpdateSafetyLeverStateRequest(TypedDict, closed=True):
    id: "capo_fis.types.safety_lever_id.SafetyLeverId"
    """<p> The ID of the safety lever. </p>"""
    state: "capo_fis.types.update_safety_lever_state_input.UpdateSafetyLeverStateInput"
    """<p> The state of the safety lever. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSafetyLeverStateRequest) -> dict:
    out: dict = {}
    import capo_fis.types.update_safety_lever_state_input

    out["state"] = capo_fis.types.update_safety_lever_state_input._serialize_json(
        value["state"]
    )
    return out
