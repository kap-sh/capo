"""Generated from Smithy shape ``com.amazonaws.qbusiness#PluginConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.plugin_id


class PluginConfiguration(TypedDict, closed=True):
    plugin_id: "capo_qbusiness.types.plugin_id.PluginId"
    """<p> The identifier of the plugin you want to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PluginConfiguration) -> dict:
    out: dict = {}
    out["pluginId"] = value["plugin_id"]
    return out
