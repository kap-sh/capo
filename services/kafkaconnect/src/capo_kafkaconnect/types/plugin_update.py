"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#PluginUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.custom_plugin_update


class PluginUpdate(TypedDict, closed=True):
    custom_plugin: "capo_kafkaconnect.types.custom_plugin_update.CustomPluginUpdate"
    """<p>The custom plugin to use for the connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PluginUpdate) -> dict:
    out: dict = {}
    import capo_kafkaconnect.types.custom_plugin_update

    out["customPlugin"] = capo_kafkaconnect.types.custom_plugin_update._serialize_json(
        value["custom_plugin"]
    )
    return out
