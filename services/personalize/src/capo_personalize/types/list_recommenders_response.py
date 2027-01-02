"""Generated from Smithy shape ``com.amazonaws.personalize#ListRecommendersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.next_token
    import capo_personalize.types.recommenders


class ListRecommendersResponse(TypedDict, closed=True):
    recommenders: NotRequired["capo_personalize.types.recommenders.Recommenders"]
    """<p>A list of the recommenders.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token for getting the next set of recommenders (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListRecommendersResponse:
    out: ListRecommendersResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommenders") is not None:
        import capo_personalize.types.recommenders

        out["recommenders"] = (
            capo_personalize.types.recommenders._deserialize_aws_json_1_1(
                data["recommenders"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
