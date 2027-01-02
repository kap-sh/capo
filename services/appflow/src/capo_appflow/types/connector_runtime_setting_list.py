"""Generated from Smithy shape ``com.amazonaws.appflow#ConnectorRuntimeSettingList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appflow.types.connector_runtime_setting

ConnectorRuntimeSettingList: TypeAlias = list[
    "capo_appflow.types.connector_runtime_setting.ConnectorRuntimeSetting"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ConnectorRuntimeSettingList:
    import capo_appflow.types.connector_runtime_setting

    out: ConnectorRuntimeSettingList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appflow.types.connector_runtime_setting._deserialize_json(item))
    return out
