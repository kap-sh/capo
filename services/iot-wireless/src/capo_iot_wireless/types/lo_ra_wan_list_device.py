"""Generated from Smithy shape ``com.amazonaws.iotwireless#LoRaWANListDevice``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.dev_eui


class LoRaWANListDevice(TypedDict, closed=True):
    dev_eui: NotRequired["capo_iot_wireless.types.dev_eui.DevEui"]
    """<p>The DevEUI value.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> LoRaWANListDevice:
    out: LoRaWANListDevice = {}  # type: ignore[typeddict-item]
    if data.get("DevEui") is not None:
        out["dev_eui"] = data["DevEui"]
    return out
