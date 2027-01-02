"""Generated from Smithy shape ``com.amazonaws.mq#__listOfEngineVersion``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.engine_version

__listOfEngineVersion: TypeAlias = list["capo_mq.types.engine_version.EngineVersion"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfEngineVersion:
    import capo_mq.types.engine_version

    out: __listOfEngineVersion = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.engine_version._deserialize_json(item))
    return out
