"""Generated from Smithy shape ``com.amazonaws.appconfig#EnvironmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appconfig.types.environment

EnvironmentList: TypeAlias = list["capo_appconfig.types.environment.Environment"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EnvironmentList:
    import capo_appconfig.types.environment

    out: EnvironmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_appconfig.types.environment._deserialize_json(item))
    return out
