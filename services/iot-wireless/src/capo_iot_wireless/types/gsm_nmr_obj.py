"""Generated from Smithy shape ``com.amazonaws.iotwireless#GsmNmrObj``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_wireless.types.bcch
    import capo_iot_wireless.types.bsic
    import capo_iot_wireless.types.global_identity
    import capo_iot_wireless.types.rx_level


class GsmNmrObj(TypedDict, closed=True):
    bsic: "capo_iot_wireless.types.bsic.BSIC"
    """<p>GSM base station identity code (BSIC).</p>"""
    bcch: "capo_iot_wireless.types.bcch.BCCH"
    """<p>GSM broadcast control channel.</p>"""
    rx_level: NotRequired["capo_iot_wireless.types.rx_level.RxLevel"]
    """<p>Rx level, which is the received signal power, measured in dBm (decibel-milliwatts).</p>"""
    global_identity: NotRequired[
        "capo_iot_wireless.types.global_identity.GlobalIdentity"
    ]
    """<p>Global identity information of the GSM object.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GsmNmrObj) -> dict:
    out: dict = {}
    out["Bsic"] = value["bsic"]
    out["Bcch"] = value["bcch"]
    if "rx_level" in value:
        out["RxLevel"] = value["rx_level"]
    if "global_identity" in value:
        import capo_iot_wireless.types.global_identity

        out["GlobalIdentity"] = capo_iot_wireless.types.global_identity._serialize_json(
            value["global_identity"]
        )
    return out
