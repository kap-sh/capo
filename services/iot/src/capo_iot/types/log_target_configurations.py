"""Generated from Smithy shape ``com.amazonaws.iot#LogTargetConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iot.types.log_target_configuration

LogTargetConfigurations: TypeAlias = list[
    "capo_iot.types.log_target_configuration.LogTargetConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LogTargetConfigurations:
    import capo_iot.types.log_target_configuration

    out: LogTargetConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(capo_iot.types.log_target_configuration._deserialize_json(item))
    return out
