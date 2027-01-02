"""Generated from Smithy shape ``com.amazonaws.iotwireless#NetworkAnalyzerMulticastGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_id

NetworkAnalyzerMulticastGroupList: TypeAlias = list[
    "capo_iot_wireless.types.multicast_group_id.MulticastGroupId"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkAnalyzerMulticastGroupList) -> list:
    return list(value)


def _deserialize_json(data: list) -> NetworkAnalyzerMulticastGroupList:
    return [item for item in data if item is not None]
