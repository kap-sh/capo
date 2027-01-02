"""Generated from Smithy shape ``com.amazonaws.qbusiness#ActionExecutionEvent``."""

import json
from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_qbusiness._protocol.eventstream import HeaderValue, Message

if TYPE_CHECKING:
    import capo_qbusiness.types.action_execution_payload
    import capo_qbusiness.types.action_payload_field_name_separator
    import capo_qbusiness.types.plugin_id


class ActionExecutionEvent(TypedDict, closed=True):
    plugin_id: "capo_qbusiness.types.plugin_id.PluginId"
    """<p>The identifier of the plugin for which the action is being requested.</p>"""
    payload: "capo_qbusiness.types.action_execution_payload.ActionExecutionPayload"
    """<p>A mapping of field names to the field values in input that an end user provides to Amazon Q Business requests to perform their plugin action. </p>"""
    payload_field_name_separator: "capo_qbusiness.types.action_payload_field_name_separator.ActionPayloadFieldNameSeparator"
    """<p>A string used to retain information about the hierarchical contexts within a action execution event payload.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ActionExecutionEvent) -> dict:
    out: dict = {}
    out["pluginId"] = value["plugin_id"]
    import capo_qbusiness.types.action_execution_payload

    out["payload"] = capo_qbusiness.types.action_execution_payload._serialize_json(
        value["payload"]
    )
    out["payloadFieldNameSeparator"] = value["payload_field_name_separator"]
    return out


def _serialize_event_json(value: ActionExecutionEvent) -> bytes:
    headers: dict[str, HeaderValue] = {
        ":message-type": "event",
        ":event-type": "actionExecutionEvent",
        ":content-type": "application/json",
    }
    payload = b""
    payload = json.dumps(_serialize_json(value)).encode("utf-8")
    return Message(headers=headers, payload=payload).encode()
