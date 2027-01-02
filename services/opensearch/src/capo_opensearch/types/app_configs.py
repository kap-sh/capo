"""Generated from Smithy shape ``com.amazonaws.opensearch#AppConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_opensearch.types.app_config

AppConfigs: TypeAlias = list["capo_opensearch.types.app_config.AppConfig"]


# --- restJson1 ser/de ---
def _serialize_json(value: AppConfigs) -> list:
    import capo_opensearch.types.app_config

    out: list = []
    for item in value:
        out.append(capo_opensearch.types.app_config._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AppConfigs:
    import capo_opensearch.types.app_config

    out: AppConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_opensearch.types.app_config._deserialize_json(item))
    return out
