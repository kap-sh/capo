"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#__listOfPlugin``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafkaconnect.types.plugin

__listOfPlugin: TypeAlias = list["capo_kafkaconnect.types.plugin.Plugin"]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfPlugin) -> list:
    import capo_kafkaconnect.types.plugin

    out: list = []
    for item in value:
        out.append(capo_kafkaconnect.types.plugin._serialize_json(item))
    return out
