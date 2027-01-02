"""Generated from Smithy shape ``com.amazonaws.iotwireless#CdmaLocalId``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.cdma_channel
    import capo_iot_wireless.types.pn_offset


class CdmaLocalId(TypedDict, closed=True):
    pn_offset: "capo_iot_wireless.types.pn_offset.PnOffset"
    """<p>Pseudo-noise offset, which is a characteristic of the signal from a cell on a radio tower.</p>"""
    cdma_channel: "capo_iot_wireless.types.cdma_channel.CdmaChannel"
    """<p>CDMA channel information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CdmaLocalId) -> dict:
    out: dict = {}
    out["PnOffset"] = value["pn_offset"]
    out["CdmaChannel"] = value["cdma_channel"]
    return out
