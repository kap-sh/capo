"""Generated from Smithy shape ``com.amazonaws.iotwireless#GsmLocalId``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.bcch
    import capo_iot_wireless.types.bsic


class GsmLocalId(TypedDict, closed=True):
    bsic: "capo_iot_wireless.types.bsic.BSIC"
    """<p>GSM base station identity code (BSIC).</p>"""
    bcch: "capo_iot_wireless.types.bcch.BCCH"
    """<p>GSM broadcast control channel.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GsmLocalId) -> dict:
    out: dict = {}
    out["Bsic"] = value["bsic"]
    out["Bcch"] = value["bcch"]
    return out
