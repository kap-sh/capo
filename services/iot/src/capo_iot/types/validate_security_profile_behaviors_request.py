"""Generated from Smithy shape ``com.amazonaws.iot#ValidateSecurityProfileBehaviorsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot.types.behaviors


class ValidateSecurityProfileBehaviorsRequest(TypedDict, closed=True):
    behaviors: "capo_iot.types.behaviors.Behaviors"
    """<p>Specifies the behaviors that, when violated by a device (thing), cause an alert.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ValidateSecurityProfileBehaviorsRequest) -> dict:
    out: dict = {}
    import capo_iot.types.behaviors

    out["behaviors"] = capo_iot.types.behaviors._serialize_json(value["behaviors"])
    return out
