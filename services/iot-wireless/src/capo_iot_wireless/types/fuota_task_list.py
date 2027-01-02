"""Generated from Smithy shape ``com.amazonaws.iotwireless#FuotaTaskList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.fuota_task

FuotaTaskList: TypeAlias = list["capo_iot_wireless.types.fuota_task.FuotaTask"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FuotaTaskList:
    import capo_iot_wireless.types.fuota_task

    out: FuotaTaskList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot_wireless.types.fuota_task._deserialize_json(item))
    return out
