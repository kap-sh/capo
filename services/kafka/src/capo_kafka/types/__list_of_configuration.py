"""Generated from Smithy shape ``com.amazonaws.kafka#__listOfConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafka.types.configuration

__listOfConfiguration: TypeAlias = list["capo_kafka.types.configuration.Configuration"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfConfiguration:
    import capo_kafka.types.configuration

    out: __listOfConfiguration = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafka.types.configuration._deserialize_json(item))
    return out
