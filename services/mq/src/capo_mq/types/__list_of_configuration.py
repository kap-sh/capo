"""Generated from Smithy shape ``com.amazonaws.mq#__listOfConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mq.types.configuration

__listOfConfiguration: TypeAlias = list["capo_mq.types.configuration.Configuration"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfConfiguration:
    import capo_mq.types.configuration

    out: __listOfConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mq.types.configuration._deserialize_json(item))
    return out
