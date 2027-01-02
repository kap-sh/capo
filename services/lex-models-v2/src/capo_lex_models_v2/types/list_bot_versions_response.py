"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListBotVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.bot_version_summary_list
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token


class ListBotVersionsResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier of the bot to list versions for.</p>"""
    bot_version_summaries: NotRequired[
        "capo_lex_models_v2.types.bot_version_summary_list.BotVersionSummaryList"
    ]
    """<p>Summary information for the bot versions that meet the filter criteria specified in the request. The length of the list is specified in the <code>maxResults</code> parameter of the request. If there are more versions available, the <code>nextToken</code> field contains a token to get the next page of results.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>A token that indicates whether there are more results to return in a response to the <code>ListBotVersions</code> operation. If the <code>nextToken</code> field is present, you send the contents as the <code>nextToken</code> parameter of a <code>ListBotAliases</code> operation request to get the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListBotVersionsResponse:
    out: ListBotVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("botVersionSummaries") is not None:
        import capo_lex_models_v2.types.bot_version_summary_list

        out["bot_version_summaries"] = (
            capo_lex_models_v2.types.bot_version_summary_list._deserialize_json(
                data["botVersionSummaries"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
