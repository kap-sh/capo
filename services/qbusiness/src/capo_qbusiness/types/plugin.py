"""Generated from Smithy shape ``com.amazonaws.qbusiness#Plugin``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.plugin_build_status
    import capo_qbusiness.types.plugin_id
    import capo_qbusiness.types.plugin_name
    import capo_qbusiness.types.plugin_state
    import capo_qbusiness.types.plugin_type
    import capo_qbusiness.types.timestamp
    import capo_qbusiness.types.url


class Plugin(TypedDict, closed=True):
    plugin_id: NotRequired["capo_qbusiness.types.plugin_id.PluginId"]
    """<p>The identifier of the plugin.</p>"""
    display_name: NotRequired["capo_qbusiness.types.plugin_name.PluginName"]
    """<p>The name of the plugin.</p>"""
    type: NotRequired["capo_qbusiness.types.plugin_type.PluginType"]
    """<p>The type of the plugin.</p>"""
    server_url: NotRequired["capo_qbusiness.types.url.Url"]
    """<p>The plugin server URL used for configuration.</p>"""
    state: NotRequired["capo_qbusiness.types.plugin_state.PluginState"]
    """<p>The current status of the plugin.</p>"""
    build_status: NotRequired[
        "capo_qbusiness.types.plugin_build_status.PluginBuildStatus"
    ]
    """<p>The status of the plugin.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp for when the plugin was created.</p>"""
    updated_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp for when the plugin was last updated.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Plugin:
    out: Plugin = {}  # type: ignore[typeddict-item]
    if data.get("pluginId") is not None:
        out["plugin_id"] = data["pluginId"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("type") is not None:
        import capo_qbusiness.types.plugin_type

        out["type"] = capo_qbusiness.types.plugin_type._deserialize_json(data["type"])
    if data.get("serverUrl") is not None:
        out["server_url"] = data["serverUrl"]
    if data.get("state") is not None:
        import capo_qbusiness.types.plugin_state

        out["state"] = capo_qbusiness.types.plugin_state._deserialize_json(
            data["state"]
        )
    if data.get("buildStatus") is not None:
        import capo_qbusiness.types.plugin_build_status

        out["build_status"] = (
            capo_qbusiness.types.plugin_build_status._deserialize_json(
                data["buildStatus"]
            )
        )
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_qbusiness.types.timestamp

        out["updated_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    return out
