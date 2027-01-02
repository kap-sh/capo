"""Generated from Smithy shape ``com.amazonaws.qbusiness#ActionReview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.action_payload_field_name_separator
    import capo_qbusiness.types.action_review_payload
    import capo_qbusiness.types.plugin_id
    import capo_qbusiness.types.plugin_type


class ActionReview(TypedDict, closed=True):
    plugin_id: NotRequired["capo_qbusiness.types.plugin_id.PluginId"]
    """<p>The identifier of the plugin associated with the action review.</p>"""
    plugin_type: NotRequired["capo_qbusiness.types.plugin_type.PluginType"]
    """<p>The type of plugin.</p>"""
    payload: NotRequired[
        "capo_qbusiness.types.action_review_payload.ActionReviewPayload"
    ]
    """<p>Field values that an end user needs to provide to Amazon Q Business for Amazon Q Business to perform the requested plugin action.</p>"""
    payload_field_name_separator: NotRequired[
        "capo_qbusiness.types.action_payload_field_name_separator.ActionPayloadFieldNameSeparator"
    ]
    """<p>A string used to retain information about the hierarchical contexts within an action review payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionReview:
    out: ActionReview = {}  # type: ignore[typeddict-item]
    if data.get("pluginId") is not None:
        out["plugin_id"] = data["pluginId"]
    if data.get("pluginType") is not None:
        import capo_qbusiness.types.plugin_type

        out["plugin_type"] = capo_qbusiness.types.plugin_type._deserialize_json(
            data["pluginType"]
        )
    if data.get("payload") is not None:
        import capo_qbusiness.types.action_review_payload

        out["payload"] = capo_qbusiness.types.action_review_payload._deserialize_json(
            data["payload"]
        )
    if data.get("payloadFieldNameSeparator") is not None:
        out["payload_field_name_separator"] = data["payloadFieldNameSeparator"]
    return out
