"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#ListRecommendationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.next_token
    import capo_bedrock_agentcore.types.recommendation_status


class ListRecommendationsRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return in the response. If the total number of results is greater than this value, use the token returned in the response in the <code>nextToken</code> field when making another request to return the next batch of results.</p>"""
    next_token: NotRequired["capo_bedrock_agentcore.types.next_token.NextToken"]
    """<p>If the total number of results is greater than the <code>maxResults</code> value provided in the request, enter the token returned in the <code>nextToken</code> field in the response in this field to return the next batch of results.</p>"""
    status_filter: NotRequired[
        "capo_bedrock_agentcore.types.recommendation_status.RecommendationStatus"
    ]
    """<p>Optional filter to return only recommendations with the specified status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRecommendationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRecommendationsRequest:
    out: ListRecommendationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("statusFilter") is not None:
        import capo_bedrock_agentcore.types.recommendation_status

        out["status_filter"] = (
            capo_bedrock_agentcore.types.recommendation_status.deserialize_json(
                data["statusFilter"]
            )
        )
    return out
