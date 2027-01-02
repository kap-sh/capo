"""Generated from Smithy shape ``com.amazonaws.iotwireless#SidewalkListDevicesForImportInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.sidewalk_positioning


class SidewalkListDevicesForImportInfo(TypedDict, closed=True):
    positioning: NotRequired[
        "capo_iot_wireless.types.sidewalk_positioning.SidewalkPositioning"
    ]
    """<p>The Positioning object of the Sidewalk device.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SidewalkListDevicesForImportInfo:
    out: SidewalkListDevicesForImportInfo = {}  # type: ignore[typeddict-item]
    if data.get("Positioning") is not None:
        import capo_iot_wireless.types.sidewalk_positioning

        out["positioning"] = (
            capo_iot_wireless.types.sidewalk_positioning._deserialize_json(
                data["Positioning"]
            )
        )
    return out
