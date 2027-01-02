"""Generated from Smithy shape ``com.amazonaws.iotwireless#JoinEuiFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.join_eui_range

JoinEuiFilters: TypeAlias = list["capo_iot_wireless.types.join_eui_range.JoinEuiRange"]


# --- restJson1 ser/de ---
def _serialize_json(value: JoinEuiFilters) -> list:
    import capo_iot_wireless.types.join_eui_range

    out: list = []
    for item in value:
        out.append(capo_iot_wireless.types.join_eui_range._serialize_json(item))
    return out


def _deserialize_json(data: list) -> JoinEuiFilters:
    import capo_iot_wireless.types.join_eui_range

    out: JoinEuiFilters = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_wireless.types.join_eui_range._deserialize_json(item))
    return out
