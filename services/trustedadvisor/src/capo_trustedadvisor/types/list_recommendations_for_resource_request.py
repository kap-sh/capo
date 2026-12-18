"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#ListRecommendationsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_trustedadvisor.types.aws_resource_arn
    import capo_trustedadvisor.types.check_arn
    import capo_trustedadvisor.types.recommendation_language
    import capo_trustedadvisor.types.recommendation_pillar
    import capo_trustedadvisor.types.resource_status


class ListRecommendationsForResourceRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page</p>"""
    aws_resource_arn: "capo_trustedadvisor.types.aws_resource_arn.AwsResourceArn"
    """<p>The ARN of the AWS resource to query recommendations for</p>"""
    pillar: NotRequired[
        "capo_trustedadvisor.types.recommendation_pillar.RecommendationPillar"
    ]
    """<p>The pillar that the recommendation belongs to</p>"""
    status: NotRequired["capo_trustedadvisor.types.resource_status.ResourceStatus"]
    """<p>The current status of the Recommendation Resource</p>"""
    check_arn: NotRequired["capo_trustedadvisor.types.check_arn.CheckArn"]
    """<p>The AWS Trusted Advisor Check ARN that relates to the Recommendation</p>"""
    language: NotRequired[
        "capo_trustedadvisor.types.recommendation_language.RecommendationLanguage"
    ]
    """<p>The ISO 639-1 code for the language that you want your recommendations to appear in.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRecommendationsForResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRecommendationsForResourceRequest:
    out: ListRecommendationsForResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("awsResourceArn") is not None:
        out["aws_resource_arn"] = data["awsResourceArn"]
    else:
        out["aws_resource_arn"] = ""
    if data.get("pillar") is not None:
        import capo_trustedadvisor.types.recommendation_pillar

        out["pillar"] = (
            capo_trustedadvisor.types.recommendation_pillar.deserialize_json(
                data["pillar"]
            )
        )
    if data.get("status") is not None:
        import capo_trustedadvisor.types.resource_status

        out["status"] = capo_trustedadvisor.types.resource_status.deserialize_json(
            data["status"]
        )
    if data.get("checkArn") is not None:
        out["check_arn"] = data["checkArn"]
    if data.get("language") is not None:
        import capo_trustedadvisor.types.recommendation_language

        out["language"] = (
            capo_trustedadvisor.types.recommendation_language.deserialize_json(
                data["language"]
            )
        )
    return out
