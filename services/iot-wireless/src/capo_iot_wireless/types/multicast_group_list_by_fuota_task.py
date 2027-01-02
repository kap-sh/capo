"""Generated from Smithy shape ``com.amazonaws.iotwireless#MulticastGroupListByFuotaTask``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.multicast_group_by_fuota_task

MulticastGroupListByFuotaTask: TypeAlias = list[
    "capo_iot_wireless.types.multicast_group_by_fuota_task.MulticastGroupByFuotaTask"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MulticastGroupListByFuotaTask:
    import capo_iot_wireless.types.multicast_group_by_fuota_task

    out: MulticastGroupListByFuotaTask = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.multicast_group_by_fuota_task._deserialize_json(
                item
            )
        )
    return out
