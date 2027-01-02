"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotResourceGenerationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version
    import capo_lex_models_v2.types.generation_summary_list
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.locale_id
    import capo_lex_models_v2.types.next_token


class ListBotResourceGenerationsResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The unique identifier of the bot for which the generation requests were made.</p>"""
    bot_version: NotRequired["capo_lex_models_v2.types.bot_version.BotVersion"]
    """<p>The version of the bot for which the generation requests were made.</p>"""
    locale_id: NotRequired["capo_lex_models_v2.types.locale_id.LocaleId"]
    """<p>The locale of the bot for which the generation requests were made.</p>"""
    generation_summaries: NotRequired[
        "capo_lex_models_v2.types.generation_summary_list.GenerationSummaryList"
    ]
    """<p>A list of objects, each containing information about a generation request for the bot locale.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the total number of results is greater than the number specified in the <code>maxResults</code>, the response returns a token in the <code>nextToken</code> field. Use this token when making a request to return the next batch of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotResourceGenerationsResponse:
    out: ListBotResourceGenerationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersion") is not None:
        out["bot_version"] = data["botVersion"]
    if data.get("localeId") is not None:
        out["locale_id"] = data["localeId"]
    if data.get("generationSummaries") is not None:
        import capo_lex_models_v2.types.generation_summary_list

        out["generation_summaries"] = (
            capo_lex_models_v2.types.generation_summary_list._deserialize_json(
                data["generationSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
