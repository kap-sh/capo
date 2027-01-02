"""Generated from Smithy shape ``com.amazonaws.detective#ListIndicatorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.ai_pagination_token
    import capo_detective.types.graph_arn
    import capo_detective.types.indicators
    import capo_detective.types.investigation_id


class ListIndicatorsResponse(TypedDict, closed=True):
    graph_arn: NotRequired["capo_detective.types.graph_arn.GraphArn"]
    """<p>The Amazon Resource Name (ARN) of the behavior graph.</p>"""
    investigation_id: NotRequired[
        "capo_detective.types.investigation_id.InvestigationId"
    ]
    """<p>The investigation ID of the investigation report.</p>"""
    next_token: NotRequired[
        "capo_detective.types.ai_pagination_token.AiPaginationToken"
    ]
    """<p>Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.</p> <p>Each pagination token expires after 24 hours. Using an expired pagination token will return a Validation Exception error.</p>"""
    indicators: NotRequired["capo_detective.types.indicators.Indicators"]
    """<p>Lists the indicators of compromise.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIndicatorsResponse:
    out: ListIndicatorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("GraphArn") is not None:
        out["graph_arn"] = data["GraphArn"]
    if data.get("InvestigationId") is not None:
        out["investigation_id"] = data["InvestigationId"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Indicators") is not None:
        import capo_detective.types.indicators

        out["indicators"] = capo_detective.types.indicators._deserialize_json(
            data["Indicators"]
        )
    return out
