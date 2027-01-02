"""Generated from Smithy shape ``com.amazonaws.controltower#GetEnabledControlOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_controltower.errors import DeserializationError

if TYPE_CHECKING:
    import capo_controltower.types.enabled_control_details


class GetEnabledControlOutput(TypedDict, closed=True):
    enabled_control_details: (
        "capo_controltower.types.enabled_control_details.EnabledControlDetails"
    )
    """<p>Information about the enabled control.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetEnabledControlOutput:
    out: GetEnabledControlOutput = {}  # type: ignore[typeddict-item]
    if data.get("enabledControlDetails") is not None:
        import capo_controltower.types.enabled_control_details

        out["enabled_control_details"] = (
            capo_controltower.types.enabled_control_details._deserialize_json(
                data["enabledControlDetails"]
            )
        )
    else:
        raise DeserializationError(
            "GetEnabledControlOutput.enabled_control_details required"
        )
    return out
