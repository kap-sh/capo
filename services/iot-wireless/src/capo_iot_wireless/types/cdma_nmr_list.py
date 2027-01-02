"""Generated from Smithy shape ``com.amazonaws.iotwireless#CdmaNmrList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.cdma_nmr_obj

CdmaNmrList: TypeAlias = list["capo_iot_wireless.types.cdma_nmr_obj.CdmaNmrObj"]


# --- restJson1 ser/de ---
def _serialize_json(value: CdmaNmrList) -> list:
    import capo_iot_wireless.types.cdma_nmr_obj

    out: list = []
    for item in value:
        out.append(capo_iot_wireless.types.cdma_nmr_obj._serialize_json(item))
    return out
