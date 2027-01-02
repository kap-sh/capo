"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#PutBotAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.alias_name
    import capo_lex_model_building_service.types.bot_name
    import capo_lex_model_building_service.types.conversation_logs_response
    import capo_lex_model_building_service.types.description
    import capo_lex_model_building_service.types.string
    import capo_lex_model_building_service.types.tag_list
    import capo_lex_model_building_service.types.timestamp
    import capo_lex_model_building_service.types.version


class PutBotAliasResponse(TypedDict, closed=True):
    name: NotRequired["capo_lex_model_building_service.types.alias_name.AliasName"]
    """<p>The name of the alias.</p>"""
    description: NotRequired[
        "capo_lex_model_building_service.types.description.Description"
    ]
    """<p>A description of the alias.</p>"""
    bot_version: NotRequired["capo_lex_model_building_service.types.version.Version"]
    """<p>The version of the bot that the alias points to.</p>"""
    bot_name: NotRequired["capo_lex_model_building_service.types.bot_name.BotName"]
    """<p>The name of the bot that the alias points to.</p>"""
    last_updated_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the bot alias was updated. When you create a resource, the creation date and the last updated date are the same.</p>"""
    created_date: NotRequired[
        "capo_lex_model_building_service.types.timestamp.Timestamp"
    ]
    """<p>The date that the bot alias was created.</p>"""
    checksum: NotRequired["capo_lex_model_building_service.types.string.String"]
    """<p>The checksum for the current version of the alias.</p>"""
    conversation_logs: NotRequired[
        "capo_lex_model_building_service.types.conversation_logs_response.ConversationLogsResponse"
    ]
    """<p>The settings that determine how Amazon Lex uses conversation logs for the alias.</p>"""
    tags: NotRequired["capo_lex_model_building_service.types.tag_list.TagList"]
    """<p>A list of tags associated with a bot.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutBotAliasResponse:
    out: PutBotAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("botName") is not None:
        out["bot_name"] = data["botName"]
    if data.get("lastUpdatedDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["last_updated_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["lastUpdatedDate"]
            )
        )
    if data.get("createdDate") is not None:
        import capo_lex_model_building_service.types.timestamp

        out["created_date"] = (
            capo_lex_model_building_service.types.timestamp._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("checksum") is not None:
        out["checksum"] = data["checksum"]
    if data.get("conversationLogs") is not None:
        import capo_lex_model_building_service.types.conversation_logs_response

        out["conversation_logs"] = (
            capo_lex_model_building_service.types.conversation_logs_response._deserialize_json(
                data["conversationLogs"]
            )
        )
    if data.get("tags") is not None:
        import capo_lex_model_building_service.types.tag_list

        out["tags"] = capo_lex_model_building_service.types.tag_list._deserialize_json(
            data["tags"]
        )
    return out
