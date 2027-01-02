"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListUtteranceMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_utterance_results
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token


class ListUtteranceMetricsResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier for the bot for which you retrieved utterance metrics.</p>"""
    results: NotRequired[
        "capo_lex_models_v2.types.analytics_utterance_results.AnalyticsUtteranceResults"
    ]
    """<p>The results for the utterance metrics.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from the ListUtteranceMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.</p> <p>Use the returned token in the nextToken parameter of a ListUtteranceMetrics request to return the next page of results. For a complete set of results, call the ListUtteranceMetrics operation until the nextToken returned in the response is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListUtteranceMetricsResponse:
    out: ListUtteranceMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("results") is not None:
        import capo_lex_models_v2.types.analytics_utterance_results

        out["results"] = (
            capo_lex_models_v2.types.analytics_utterance_results._deserialize_json(
                data["results"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
