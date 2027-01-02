"""Generated from Smithy shape ``com.amazonaws.athena#EngineVersionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.engine_version

EngineVersionsList: TypeAlias = list["capo_athena.types.engine_version.EngineVersion"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EngineVersionsList:
    import capo_athena.types.engine_version

    out: EngineVersionsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.engine_version._deserialize_json(item))
    return out
