"""Generated from Smithy shape ``com.amazonaws.sesv2#ListRecommendationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sesv2.types.next_token
    import capo_sesv2.types.recommendations_list


class ListRecommendationsResponse(TypedDict, closed=True):
    recommendations: NotRequired[
        "capo_sesv2.types.recommendations_list.RecommendationsList"
    ]
    """<p>The recommendations applicable to your account.</p>"""
    next_token: NotRequired["capo_sesv2.types.next_token.NextToken"]
    """<p>A string token indicating that there might be additional recommendations available to be listed. Use the token provided in the <code>ListRecommendationsResponse</code> to use in the subsequent call to <code>ListRecommendations</code> with the same parameters to retrieve the next page of recommendations.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListRecommendationsResponse:
    out: ListRecommendationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Recommendations") is not None:
        import capo_sesv2.types.recommendations_list

        out["recommendations"] = (
            capo_sesv2.types.recommendations_list._deserialize_json(
                data["Recommendations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
