"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#__listOfPluginDescription``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kafkaconnect.types.plugin_description

__listOfPluginDescription: TypeAlias = list[
    "capo_kafkaconnect.types.plugin_description.PluginDescription"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfPluginDescription:
    import capo_kafkaconnect.types.plugin_description

    out: __listOfPluginDescription = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kafkaconnect.types.plugin_description._deserialize_json(item))
    return out
