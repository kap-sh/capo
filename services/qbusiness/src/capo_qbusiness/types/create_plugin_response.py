"""Generated from Smithy shape ``com.amazonaws.qbusiness#CreatePluginResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.plugin_arn
    import capo_qbusiness.types.plugin_build_status
    import capo_qbusiness.types.plugin_id


class CreatePluginResponse(TypedDict, closed=True):
    plugin_id: NotRequired["capo_qbusiness.types.plugin_id.PluginId"]
    """<p>The identifier of the plugin created.</p>"""
    plugin_arn: NotRequired["capo_qbusiness.types.plugin_arn.PluginArn"]
    """<p>The Amazon Resource Name (ARN) of a plugin.</p>"""
    build_status: NotRequired[
        "capo_qbusiness.types.plugin_build_status.PluginBuildStatus"
    ]
    """<p>The current status of a plugin. A plugin is modified asynchronously.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreatePluginResponse:
    out: CreatePluginResponse = {}  # type: ignore[typeddict-item]
    if data.get("pluginId") is not None:
        out["plugin_id"] = data["pluginId"]
    if data.get("pluginArn") is not None:
        out["plugin_arn"] = data["pluginArn"]
    if data.get("buildStatus") is not None:
        import capo_qbusiness.types.plugin_build_status

        out["build_status"] = (
            capo_qbusiness.types.plugin_build_status._deserialize_json(
                data["buildStatus"]
            )
        )
    return out
