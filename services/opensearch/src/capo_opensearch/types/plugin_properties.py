"""Generated from Smithy shape ``com.amazonaws.opensearch#PluginProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.plugin_class_name
    import capo_opensearch.types.plugin_description
    import capo_opensearch.types.plugin_name
    import capo_opensearch.types.plugin_version
    import capo_opensearch.types.uncompressed_plugin_size_in_bytes


class PluginProperties(TypedDict, closed=True):
    name: NotRequired["capo_opensearch.types.plugin_name.PluginName"]
    """<p>The name of the plugin.</p>"""
    description: NotRequired[
        "capo_opensearch.types.plugin_description.PluginDescription"
    ]
    """<p>The description of the plugin.</p>"""
    version: NotRequired["capo_opensearch.types.plugin_version.PluginVersion"]
    """<p>The version of the plugin.</p>"""
    class_name: NotRequired["capo_opensearch.types.plugin_class_name.PluginClassName"]
    """<p>The name of the class to load.</p>"""
    uncompressed_size_in_bytes: NotRequired[
        "capo_opensearch.types.uncompressed_plugin_size_in_bytes.UncompressedPluginSizeInBytes"
    ]
    """<p>The uncompressed size of the plugin.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PluginProperties:
    out: PluginProperties = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("Version") is not None:
        out["version"] = data["Version"]
    if data.get("ClassName") is not None:
        out["class_name"] = data["ClassName"]
    if data.get("UncompressedSizeInBytes") is not None:
        out["uncompressed_size_in_bytes"] = data["UncompressedSizeInBytes"]
    return out
