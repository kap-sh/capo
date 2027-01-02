"""Generated from Smithy shape ``com.amazonaws.detective#ListInvestigationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_detective.types.ai_pagination_token
    import capo_detective.types.investigation_details


class ListInvestigationsResponse(TypedDict, closed=True):
    investigation_details: NotRequired[
        "capo_detective.types.investigation_details.InvestigationDetails"
    ]
    """<p>Lists the summary of uncommon behavior or malicious activity which indicates a compromise.</p>"""
    next_token: NotRequired[
        "capo_detective.types.ai_pagination_token.AiPaginationToken"
    ]
    """<p>Lists if there are more results available. The value of nextToken is a unique pagination token for each page. Repeat the call using the returned token to retrieve the next page. Keep all other arguments unchanged.</p> <p>Each pagination token expires after 24 hours. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListInvestigationsResponse:
    out: ListInvestigationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("InvestigationDetails") is not None:
        import capo_detective.types.investigation_details

        out["investigation_details"] = (
            capo_detective.types.investigation_details._deserialize_json(
                data["InvestigationDetails"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
