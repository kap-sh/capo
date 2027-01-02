"""Generated from Smithy shape ``com.amazonaws.iotwireless#SidewalkUpdateWirelessDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.sidewalk_positioning


class SidewalkUpdateWirelessDevice(TypedDict, closed=True):
    positioning: NotRequired[
        "capo_iot_wireless.types.sidewalk_positioning.SidewalkPositioning"
    ]
    """<p>The Positioning object of the Sidewalk device.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SidewalkUpdateWirelessDevice) -> dict:
    out: dict = {}
    if "positioning" in value:
        import capo_iot_wireless.types.sidewalk_positioning

        out["Positioning"] = (
            capo_iot_wireless.types.sidewalk_positioning._serialize_json(
                value["positioning"]
            )
        )
    return out
