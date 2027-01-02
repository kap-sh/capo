"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotAnalyzerHistoryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_analyzer_history_list
    import capo_lex_models_v2.types.draft_bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.next_token


class ListBotAnalyzerHistoryResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale identifier used to filter the history.</p>"""
    bot_version: NotRequired[
        "capo_lex_models_v2.types.draft_bot_version.DraftBotVersion"
    ]
    """<p>The bot version used to filter the history.</p>"""
    bot_analyzer_history_list: NotRequired[
        "capo_lex_models_v2.types.bot_analyzer_history_list.BotAnalyzerHistoryList"
    ]
    """<p>A list of historical analysis executions, ordered by creation date with the most recent first.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response is truncated, this token can be used in a subsequent request to retrieve the next page of history entries.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotAnalyzerHistoryResponse:
    out: ListBotAnalyzerHistoryResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("botAnalyzerHistoryList") is not None:
        import capo_lex_models_v2.types.bot_analyzer_history_list

        out["bot_analyzer_history_list"] = (
            capo_lex_models_v2.types.bot_analyzer_history_list._deserialize_json(
                data["botAnalyzerHistoryList"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
