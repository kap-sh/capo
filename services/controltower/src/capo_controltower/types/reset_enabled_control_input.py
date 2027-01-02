"""Generated from Smithy shape ``com.amazonaws.controltower#ResetEnabledControlInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_controltower.types.arn


class ResetEnabledControlInput(TypedDict, closed=True):
    enabled_control_identifier: "capo_controltower.types.arn.Arn"
    """<p>The ARN of the enabled control to be reset.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ResetEnabledControlInput) -> dict:
    out: dict = {}
    out["enabledControlIdentifier"] = value["enabled_control_identifier"]
    return out
