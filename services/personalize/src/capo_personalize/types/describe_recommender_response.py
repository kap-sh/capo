"""Generated from Smithy shape ``com.amazonaws.personalize#DescribeRecommenderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.recommender


class DescribeRecommenderResponse(TypedDict, closed=True):
    recommender: NotRequired["capo_personalize.types.recommender.Recommender"]
    """<p>The properties of the recommender.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeRecommenderResponse:
    out: DescribeRecommenderResponse = {}  # type: ignore[typeddict-item]
    if data.get("recommender") is not None:
        import capo_personalize.types.recommender

        out["recommender"] = (
            capo_personalize.types.recommender._deserialize_aws_json_1_1(
                data["recommender"]
            )
        )
    return out
