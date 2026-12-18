"""Generated from Smithy shape ``com.amazonaws.qbusiness#DeleteChatResponseConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.application_id
    import capo_qbusiness.types.chat_response_configuration_id


class DeleteChatResponseConfigurationRequest(TypedDict, closed=True):
    application_id: "capo_qbusiness.types.application_id.ApplicationId"
    """<p>The unique identifier of theAmazon Q Business application from which to delete the chat response configuration.</p>"""
    chat_response_configuration_id: "capo_qbusiness.types.chat_response_configuration_id.ChatResponseConfigurationId"
    """<p>The unique identifier of the chat response configuration to delete from the specified application. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteChatResponseConfigurationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteChatResponseConfigurationRequest:
    out: DeleteChatResponseConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("applicationId") is not None:
        out["application_id"] = data["applicationId"]
    else:
        out["application_id"] = ""
    if data.get("chatResponseConfigurationId") is not None:
        out["chat_response_configuration_id"] = data["chatResponseConfigurationId"]
    else:
        out["chat_response_configuration_id"] = ""
    return out
