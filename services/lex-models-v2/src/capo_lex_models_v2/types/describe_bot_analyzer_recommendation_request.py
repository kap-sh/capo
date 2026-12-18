"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#DescribeBotAnalyzerRecommendationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_models_v2.types.id
    import capo_lex_models_v2.types.max_results
    import capo_lex_models_v2.types.next_token
    import capo_lex_models_v2.types.uuid


class DescribeBotAnalyzerRecommendationRequest(TypedDict, closed=True):
    bot_id: "capo_lex_models_v2.types.id.Id"
    """<p>The unique identifier of the bot.</p>"""
    bot_analyzer_request_id: "capo_lex_models_v2.types.uuid.UUID"
    """<p>The unique identifier of the analysis request.</p>"""
    next_token: NotRequired["capo_lex_models_v2.types.next_token.NextToken"]
    """<p>If the response from a previous request was truncated, the <code>nextToken</code> value is used to retrieve the next page of recommendations.</p>"""
    max_results: NotRequired["capo_lex_models_v2.types.max_results.MaxResults"]
    """<p>The maximum number of recommendations to return in the response. The default is 5.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeBotAnalyzerRecommendationRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_json(data: dict) -> DescribeBotAnalyzerRecommendationRequest:
    out: DescribeBotAnalyzerRecommendationRequest = {}  # type: ignore[typeddict-item]
    if data.get("botId") is not None:
        out["bot_id"] = data["botId"]
    else:
        out["bot_id"] = ""
    if data.get("botAnalyzerRequestId") is not None:
        out["bot_analyzer_request_id"] = data["botAnalyzerRequestId"]
    else:
        out["bot_analyzer_request_id"] = ""
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out
