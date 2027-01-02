"""Generated from Smithy shape ``com.amazonaws.qconnect#MessageData``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_qconnect.errors import DeserializationError, SerializationError
from capo_qconnect.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_qconnect.types.json_document
    import capo_qconnect.types.text_message
    import capo_qconnect.types.tool_use_result_data


class MessageDataTextMember(TypedDict, closed=True):
    text: "capo_qconnect.types.text_message.TextMessage"


class MessageDataToolUseResultMember(TypedDict, closed=True):
    toolUseResult: "capo_qconnect.types.tool_use_result_data.ToolUseResultData"


class MessageDataDataMember(TypedDict, closed=True):
    data: "capo_qconnect.types.json_document.JSONDocument"


MessageData: TypeAlias = (
    MessageDataTextMember
    | MessageDataToolUseResultMember
    | MessageDataDataMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: MessageData) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"MessageData: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "text" in value:
        import capo_qconnect.types.text_message

        return {"text": capo_qconnect.types.text_message._serialize_json(value["text"])}
    elif "toolUseResult" in value:
        import capo_qconnect.types.tool_use_result_data

        return {
            "toolUseResult": capo_qconnect.types.tool_use_result_data._serialize_json(
                value["toolUseResult"]
            )
        }
    elif "data" in value:
        return {"data": value["data"]}
    else:
        raise SerializationError("MessageData: no variant present")


def _deserialize_json(data: dict) -> MessageData:
    if data.get("text") is not None:
        import capo_qconnect.types.text_message

        return {
            "text": capo_qconnect.types.text_message._deserialize_json(data["text"])
        }
    elif data.get("toolUseResult") is not None:
        import capo_qconnect.types.tool_use_result_data

        return {
            "toolUseResult": capo_qconnect.types.tool_use_result_data._deserialize_json(
                data["toolUseResult"]
            )
        }
    elif data.get("data") is not None:
        return {"data": data["data"]}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("MessageData: no recognized variant key")


def _redact_sensitive(value: MessageData) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        import capo_qconnect.types.text_message

        out["text"] = capo_qconnect.types.text_message._redact_sensitive(value["text"])
    if "toolUseResult" in value:
        import capo_qconnect.types.tool_use_result_data

        out["toolUseResult"] = (
            capo_qconnect.types.tool_use_result_data._redact_sensitive(
                value["toolUseResult"]
            )
        )
    if "data" in value:
        out["data"] = "*** Sensitive Data Redacted ***"
    return out
