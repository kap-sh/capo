"""Generated from Smithy shape ``com.amazonaws.synthetics#EngineConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_synthetics.types.engine_config

EngineConfigs: TypeAlias = list["capo_synthetics.types.engine_config.EngineConfig"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EngineConfigs:
    import capo_synthetics.types.engine_config

    out: EngineConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_synthetics.types.engine_config._deserialize_json(item))
    return out
