"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#__listOfPluginUpdate``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafkaconnect.types.plugin_update

__listOfPluginUpdate: TypeAlias = list[
    "capo_kafkaconnect.types.plugin_update.PluginUpdate"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfPluginUpdate) -> list:
    import capo_kafkaconnect.types.plugin_update

    out: list = []
    for item in value:
        out.append(capo_kafkaconnect.types.plugin_update._serialize_json(item))
    return out
