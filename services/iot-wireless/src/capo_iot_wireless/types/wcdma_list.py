"""Generated from Smithy shape ``com.amazonaws.iotwireless#WcdmaList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.wcdma_obj

WcdmaList: TypeAlias = list["capo_iot_wireless.types.wcdma_obj.WcdmaObj"]


# --- restJson1 ser/de ---
def _serialize_json(value: WcdmaList) -> list:
    import capo_iot_wireless.types.wcdma_obj

    out: list = []
    for item in value:
        out.append(capo_iot_wireless.types.wcdma_obj._serialize_json(item))
    return out
