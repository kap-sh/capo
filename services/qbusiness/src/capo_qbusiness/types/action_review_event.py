"""Generated from Smithy shape ``com.amazonaws.qbusiness#ActionReviewEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_qbusiness._protocol.eventstream import Message

if TYPE_CHECKING:
    import capo_qbusiness.types.action_payload_field_name_separator
    import capo_qbusiness.types.action_review_payload
    import capo_qbusiness.types.conversation_id
    import capo_qbusiness.types.message_id
    import capo_qbusiness.types.plugin_id
    import capo_qbusiness.types.plugin_type


class ActionReviewEvent(TypedDict, closed=True):
    conversation_id: NotRequired["capo_qbusiness.types.conversation_id.ConversationId"]
    """<p>The identifier of the conversation with which the action review event is associated.</p>"""
    user_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of the conversation with which the plugin action is associated.</p>"""
    system_message_id: NotRequired["capo_qbusiness.types.message_id.MessageId"]
    """<p>The identifier of an Amazon Q Business AI generated associated with the action review event.</p>"""
    plugin_id: NotRequired["capo_qbusiness.types.plugin_id.PluginId"]
    """<p>The identifier of the plugin associated with the action review event.</p>"""
    plugin_type: NotRequired["capo_qbusiness.types.plugin_type.PluginType"]
    """<p>The type of plugin.</p>"""
    payload: NotRequired[
        "capo_qbusiness.types.action_review_payload.ActionReviewPayload"
    ]
    """<p>Field values that an end user needs to provide to Amazon Q Business for Amazon Q Business to perform the requested plugin action.</p>"""
    payload_field_name_separator: NotRequired[
        "capo_qbusiness.types.action_payload_field_name_separator.ActionPayloadFieldNameSeparator"
    ]
    """<p>A string used to retain information about the hierarchical contexts within an action review event payload.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ActionReviewEvent:
    out: ActionReviewEvent = {}  # type: ignore[typeddict-item]
    if data.get("conversationId") is not None:
        out["conversation_id"] = data["conversationId"]
    if data.get("userMessageId") is not None:
        out["user_message_id"] = data["userMessageId"]
    if data.get("systemMessageId") is not None:
        out["system_message_id"] = data["systemMessageId"]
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


def _deserialize_event_json(message: Message) -> ActionReviewEvent:
    headers = message.headers  # noqa: F841
    payload = message.payload  # noqa: F841
    out: ActionReviewEvent = {}  # type: ignore[typeddict-item]
    if payload:
        out = _deserialize_json(json.loads(payload))
    return out
