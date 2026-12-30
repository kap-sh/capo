"""Generated from Smithy shape ``com.amazonaws.iotwireless#GsmNmrList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.gsm_nmr_obj

GsmNmrList: TypeAlias = list["capo_iot_wireless.types.gsm_nmr_obj.GsmNmrObj"]


# --- restJson1 ser/de ---
def serialize_json(value: GsmNmrList) -> list:
    import capo_iot_wireless.types.gsm_nmr_obj

    out: list = []
    for item in value:
        out.append(capo_iot_wireless.types.gsm_nmr_obj.serialize_json(item))
    return out
