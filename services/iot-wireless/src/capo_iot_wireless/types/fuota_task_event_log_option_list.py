"""Generated from Smithy shape ``com.amazonaws.iotwireless#FuotaTaskEventLogOptionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot_wireless.types.fuota_task_event_log_option

FuotaTaskEventLogOptionList: TypeAlias = list[
    "capo_iot_wireless.types.fuota_task_event_log_option.FuotaTaskEventLogOption"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FuotaTaskEventLogOptionList) -> list:
    import capo_iot_wireless.types.fuota_task_event_log_option

    out: list = []
    for item in value:
        out.append(
            capo_iot_wireless.types.fuota_task_event_log_option._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> FuotaTaskEventLogOptionList:
    import capo_iot_wireless.types.fuota_task_event_log_option

    out: FuotaTaskEventLogOptionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iot_wireless.types.fuota_task_event_log_option._deserialize_json(item)
        )
    return out
