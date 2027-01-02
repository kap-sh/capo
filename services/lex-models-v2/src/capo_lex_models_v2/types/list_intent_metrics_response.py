"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListIntentMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_intent_results
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token


class ListIntentMetricsResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier for the bot for which you retrieved intent metrics.</p>"""
    results: NotRequired[
        "capo_lex_models_v2.types.analytics_intent_results.AnalyticsIntentResults"
    ]
    """<p>The results for the intent metrics.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from the ListIntentMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.</p> <p>Use the returned token in the nextToken parameter of a ListIntentMetrics request to return the next page of results. For a complete set of results, call the ListIntentMetrics operation until the nextToken returned in the response is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIntentMetricsResponse:
    out: ListIntentMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("results") is not None:
        import capo_lex_models_v2.types.analytics_intent_results

        out["results"] = (
            capo_lex_models_v2.types.analytics_intent_results._deserialize_json(
                data["results"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
