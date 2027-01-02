"""Generated from Smithy shape ``com.amazonaws.greengrass#__listOfLogger``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrass.types.logger

__listOfLogger: TypeAlias = list["capo_greengrass.types.logger.Logger"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfLogger) -> list:
    import capo_greengrass.types.logger

    out: list = []
    for item in value:
        out.append(capo_greengrass.types.logger._serialize_json(item))
    return out


def _deserialize_json(data: list) -> __listOfLogger:
    import capo_greengrass.types.logger

    out: __listOfLogger = []
    for item in data:
        if item is None:
            continue
        out.append(capo_greengrass.types.logger._deserialize_json(item))
    return out
