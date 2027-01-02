"""Generated from Smithy shape ``com.amazonaws.qbusiness#GetChatResponseConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_qbusiness.types.chat_response_configuration_arn
    import capo_qbusiness.types.chat_response_configuration_detail
    import capo_qbusiness.types.chat_response_configuration_id
    import capo_qbusiness.types.display_name
    import capo_qbusiness.types.timestamp


class GetChatResponseConfigurationResponse(TypedDict, closed=True):
    chat_response_configuration_id: NotRequired[
        "capo_qbusiness.types.chat_response_configuration_id.ChatResponseConfigurationId"
    ]
    """<p>The unique identifier of the retrieved chat response configuration.</p>"""
    chat_response_configuration_arn: NotRequired[
        "capo_qbusiness.types.chat_response_configuration_arn.ChatResponseConfigurationArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the retrieved chat response configuration, which uniquely identifies the resource across all Amazon Web Services services. </p>"""
    display_name: NotRequired["capo_qbusiness.types.display_name.DisplayName"]
    """<p>The human-readable name of the retrieved chat response configuration, making it easier to identify among multiple configurations.</p>"""
    created_at: NotRequired["capo_qbusiness.types.timestamp.Timestamp"]
    """<p>The timestamp indicating when the chat response configuration was initially created.</p>"""
    in_use_configuration: NotRequired[
        "capo_qbusiness.types.chat_response_configuration_detail.ChatResponseConfigurationDetail"
    ]
    """<p>The currently active configuration settings that are being used to generate responses in the Amazon Q Business application.</p>"""
    last_update_configuration: NotRequired[
        "capo_qbusiness.types.chat_response_configuration_detail.ChatResponseConfigurationDetail"
    ]
    """<p>Information about the most recent update to the configuration, including timestamp and modification details.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetChatResponseConfigurationResponse:
    out: GetChatResponseConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("chatResponseConfigurationId") is not None:
        out["chat_response_configuration_id"] = data["chatResponseConfigurationId"]
    if data.get("chatResponseConfigurationArn") is not None:
        out["chat_response_configuration_arn"] = data["chatResponseConfigurationArn"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("createdAt") is not None:
        import capo_qbusiness.types.timestamp

        out["created_at"] = capo_qbusiness.types.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("inUseConfiguration") is not None:
        import capo_qbusiness.types.chat_response_configuration_detail

        out["in_use_configuration"] = (
            capo_qbusiness.types.chat_response_configuration_detail._deserialize_json(
                data["inUseConfiguration"]
            )
        )
    if data.get("lastUpdateConfiguration") is not None:
        import capo_qbusiness.types.chat_response_configuration_detail

        out["last_update_configuration"] = (
            capo_qbusiness.types.chat_response_configuration_detail._deserialize_json(
                data["lastUpdateConfiguration"]
            )
        )
    return out
