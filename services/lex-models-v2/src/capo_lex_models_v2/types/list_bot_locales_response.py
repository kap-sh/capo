"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotLocalesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_locale_summary_list
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token


class ListBotLocalesResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot to list locales for.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The version of the bot.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>A token that indicates whether there are more results to return in a response to the <code>ListBotLocales</code> operation. If the <code>nextToken</code> field is present, you send the contents as the <code>nextToken</code> parameter of a <code>ListBotLocales</code> operation request to get the next page of results.</p>"""
    bot_locale_summaries: NotRequired[
        "capo_lex_models_v2.types.bot_locale_summary_list.BotLocaleSummaryList"
    ]
    """<p>Summary information for the locales that meet the filter criteria specified in the request. The length of the list is specified in the <code>maxResults</code> parameter of the request. If there are more locales available, the <code>nextToken</code> field contains a token to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotLocalesResponse:
    out: ListBotLocalesResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("botLocaleSummaries") is not None:
        import capo_lex_models_v2.types.bot_locale_summary_list

        out["bot_locale_summaries"] = (
            capo_lex_models_v2.types.bot_locale_summary_list._deserialize_json(
                data["botLocaleSummaries"]
            )
        )
    return out
