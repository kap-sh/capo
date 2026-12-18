"""Generated from Smithy shape ``com.amazonaws.qbusiness#ListPluginActionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.max_results_integer_for_list_plugin_actions
    import capo_qbusiness.types.next_token
    import capo_qbusiness.types.plugin_id


class ListPluginActionsRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The identifier of the Amazon Q Business application the plugin is attached to.</p>"""
    plugin_id: "capo_qbusiness.types.plugin_id.PluginId"
    """<p>The identifier of the Amazon Q Business plugin.</p>"""
    next_token: NotRequired["capo_qbusiness.types.next_token.NextToken"]
    """<p>If the number of plugin actions returned exceeds <code>maxResults</code>, Amazon Q Business returns a next token as a pagination token to retrieve the next set of plugin actions.</p>"""
    max_results: NotRequired[
        "capo_qbusiness.types.max_results_integer_for_list_plugin_actions.MaxResultsIntegerForListPluginActions"
    ]
    """<p>The maximum number of plugin actions to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListPluginActionsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListPluginActionsRequest:
    out: ListPluginActionsRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("pluginId") is not None:
        out["plugin_id"] = data["pluginId"]
    else:
        out["plugin_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
