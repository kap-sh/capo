"""Generated from Smithy shape ``com.amazonaws.iotwireless#GlobalIdentity``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.geran_cid
    import capo_iot_wireless.types.lac


class GlobalIdentity(TypedDict, closed=True):
    lac: "capo_iot_wireless.types.lac.LAC"
    """<p>Location area code of the global identity.</p>"""
    geran_cid: "capo_iot_wireless.types.geran_cid.GeranCid"
    """<p>GERAN (GSM EDGE Radio Access Network) cell global identifier.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GlobalIdentity) -> dict:
    out: dict = {}
    out["Lac"] = value["lac"]
    out["GeranCid"] = value["geran_cid"]
    return out
