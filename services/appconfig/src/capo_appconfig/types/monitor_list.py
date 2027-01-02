"""Generated from Smithy shape ``com.amazonaws.appconfig#MonitorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.monitor

MonitorList: TypeAlias = list["capo_appconfig.types.monitor.Monitor"]


# --- restJson1 ser/de ---
def _serialize_json(value: MonitorList) -> list:
    import capo_appconfig.types.monitor

    out: list = []
    for item in value:
        out.append(capo_appconfig.types.monitor._serialize_json(item))
    return out


def _deserialize_json(data: list) -> MonitorList:
    import capo_appconfig.types.monitor

    out: MonitorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.monitor._deserialize_json(item))
    return out
