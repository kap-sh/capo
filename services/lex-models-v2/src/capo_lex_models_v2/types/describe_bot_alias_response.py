"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeBotAliasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_alias_history_events_list
    import capo_lex_models_v2.types.bot_alias_id
    import capo_lex_models_v2.types.bot_alias_locale_settings_map
    import capo_lex_models_v2.types.bot_alias_status
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.conversation_log_settings
    import capo_lex_models_v2.types.description
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.name
    import capo_lex_models_v2.types.parent_bot_networks
    import capo_lex_models_v2.types.sentiment_analysis_settings
    import capo_lex_models_v2.types.timestamp


class DescribeBotAliasResponse(TypedDict, closed=True):
    bot_alias_id: NotRequired["capo_lex_models_v2.types.bot_alias_id.BotAliasId"]
    """<p>The identifier of the bot alias.</p>"""
    bot_alias_name: NotRequired["capo_lex_models_v2.types.name.Name"]
    """<p>The name of the bot alias.</p>"""
    description: NotRequired["capo_lex_models_v2.types.description.Description"]
    """<p>The description of the bot alias.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The version of the bot associated with the bot alias.</p>"""
    bot_alias_locale_settings: NotRequired[
        "capo_lex_models_v2.types.bot_alias_locale_settings_map.BotAliasLocaleSettingsMap"
    ]
    """<p>The locale settings that are unique to the alias.</p>"""
    conversation_log_settings: NotRequired[
        "capo_lex_models_v2.types.conversation_log_settings.ConversationLogSettings"
    ]
    """<p>Specifics of how Amazon Lex logs text and audio conversations with the bot associated with the alias.</p>"""
    sentiment_analysis_settings: NotRequired[
        "capo_lex_models_v2.types.sentiment_analysis_settings.SentimentAnalysisSettings"
    ]
    bot_alias_history_events: NotRequired[
        "capo_lex_models_v2.types.bot_alias_history_events_list.BotAliasHistoryEventsList"
    ]
    """<p>A list of events that affect a bot alias. For example, an event is recorded when the version that the alias points to changes.</p>"""
    bot_alias_status: NotRequired[
        "capo_lex_models_v2.types.bot_alias_status.BotAliasStatus"
    ]
    """<p>The current status of the alias. When the alias is <code>Available</code>, the alias is ready for use with your bot.</p>"""
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot associated with the bot alias.</p>"""
    creation_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the alias was created.</p>"""
    last_updated_date_time: NotRequired["capo_lex_models_v2.types.timestamp.Timestamp"]
    """<p>A timestamp of the date and time that the alias was last updated.</p>"""
    parent_bot_networks: NotRequired[
        "capo_lex_models_v2.types.parent_bot_networks.ParentBotNetworks"
    ]
    """<p>A list of the networks to which the bot alias you described belongs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeBotAliasResponse:
    out: DescribeBotAliasResponse = {}  # type: ignore[typeddict-item]
    if data.get("botAliasId") is not None:
        out["bot_alias_id"] = data["botAliasId"]
    if data.get("botAliasName") is not None:
        out["bot_alias_name"] = data["botAliasName"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("botAliasLocaleSettings") is not None:
        import capo_lex_models_v2.types.bot_alias_locale_settings_map

        out["bot_alias_locale_settings"] = (
            capo_lex_models_v2.types.bot_alias_locale_settings_map._deserialize_json(
                data["botAliasLocaleSettings"]
            )
        )
    if data.get("conversationLogSettings") is not None:
        import capo_lex_models_v2.types.conversation_log_settings

        out["conversation_log_settings"] = (
            capo_lex_models_v2.types.conversation_log_settings._deserialize_json(
                data["conversationLogSettings"]
            )
        )
    if data.get("sentimentAnalysisSettings") is not None:
        import capo_lex_models_v2.types.sentiment_analysis_settings

        out["sentiment_analysis_settings"] = (
            capo_lex_models_v2.types.sentiment_analysis_settings._deserialize_json(
                data["sentimentAnalysisSettings"]
            )
        )
    if data.get("botAliasHistoryEvents") is not None:
        import capo_lex_models_v2.types.bot_alias_history_events_list

        out["bot_alias_history_events"] = (
            capo_lex_models_v2.types.bot_alias_history_events_list._deserialize_json(
                data["botAliasHistoryEvents"]
            )
        )
    if data.get("botAliasStatus") is not None:
        import capo_lex_models_v2.types.bot_alias_status

        out["bot_alias_status"] = (
            capo_lex_models_v2.types.bot_alias_status._deserialize_json(
                data["botAliasStatus"]
            )
        )
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("creationDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["creation_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["creationDateTime"]
            )
        )
    if data.get("lastUpdatedDateTime") is not None:
        import capo_lex_models_v2.types.timestamp

        out["last_updated_date_time"] = (
            capo_lex_models_v2.types.timestamp._deserialize_json(
                data["lastUpdatedDateTime"]
            )
        )
    if data.get("parentBotNetworks") is not None:
        import capo_lex_models_v2.types.parent_bot_networks

        out["parent_bot_networks"] = (
            capo_lex_models_v2.types.parent_bot_networks._deserialize_json(
                data["parentBotNetworks"]
            )
        )
    return out
