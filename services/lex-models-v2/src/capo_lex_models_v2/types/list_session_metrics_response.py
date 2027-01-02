"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#ListSessionMetricsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.analytics_session_results
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.next_token


class ListSessionMetricsResponse(TypedDict, closed=True):
    bot_id: NotRequired["capo_lex_models_v2.types.id.Id"]
    """<p>The identifier for the bot for which you retrieved session metrics.</p>"""
    results: NotRequired[
        "capo_lex_models_v2.types.analytics_session_results.AnalyticsSessionResults"
    ]
    """<p>The results for the session metrics.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from the ListSessionMetrics operation contains more results than specified in the maxResults parameter, a token is returned in the response.</p> <p>Use the returned token in the nextToken parameter of a ListSessionMetrics request to return the next page of results. For a complete set of results, call the ListSessionMetrics operation until the nextToken returned in the response is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListSessionMetricsResponse:
    out: ListSessionMetricsResponse = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    if data.get("results") is not None:
        import capo_lex_models_v2.types.analytics_session_results

        out["results"] = (
            capo_lex_models_v2.types.analytics_session_results._deserialize_json(
                data["results"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
