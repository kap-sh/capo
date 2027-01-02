"""Generated from Smithy shape ``com.amazonaws.braket#DeviceQueueInfoList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_braket.types.device_queue_info

DeviceQueueInfoList: TypeAlias = list[
    "capo_braket.types.device_queue_info.DeviceQueueInfo"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DeviceQueueInfoList:
    import capo_braket.types.device_queue_info

    out: DeviceQueueInfoList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_braket.types.device_queue_info._deserialize_json(item))
    return out
