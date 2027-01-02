"""Generated from Smithy shape ``com.amazonaws.iotwireless#NetIdFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.net_id

NetIdFilters: TypeAlias = list["capo_iot_wireless.types.net_id.NetId"]


# --- restJson1 ser/de ---
def _serialize_json(value: NetIdFilters) -> list:
    return list(value)


def _deserialize_json(data: list) -> NetIdFilters:
    return [item for item in data if item is not None]
