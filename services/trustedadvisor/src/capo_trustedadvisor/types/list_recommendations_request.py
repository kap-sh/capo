"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#ListRecommendationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_trustedadvisor.types.check_identifier
    import capo_trustedadvisor.types.recommendation_aws_service
    import capo_trustedadvisor.types.recommendation_language
    import capo_trustedadvisor.types.recommendation_pillar
    import capo_trustedadvisor.types.recommendation_source
    import capo_trustedadvisor.types.recommendation_status
    import capo_trustedadvisor.types.recommendation_type


class ListRecommendationsRequest(TypedDict, closed=True):
    next_token: NotRequired["str"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results. </p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of results to return per page.</p>"""
    type: NotRequired[
        "capo_trustedadvisor.types.recommendation_type.RecommendationType"
    ]
    """<p>The type of the Recommendation</p>"""
    status: NotRequired[
        "capo_trustedadvisor.types.recommendation_status.RecommendationStatus"
    ]
    """<p>The status of the Recommendation</p>"""
    pillar: NotRequired[
        "capo_trustedadvisor.types.recommendation_pillar.RecommendationPillar"
    ]
    """<p>The pillar of the Recommendation</p>"""
    aws_service: NotRequired[
        "capo_trustedadvisor.types.recommendation_aws_service.RecommendationAwsService"
    ]
    """<p>The aws service associated with the Recommendation</p>"""
    source: NotRequired[
        "capo_trustedadvisor.types.recommendation_source.RecommendationSource"
    ]
    """<p>The source of the Recommendation</p>"""
    check_identifier: NotRequired[
        "capo_trustedadvisor.types.check_identifier.CheckIdentifier"
    ]
    """<p>The check identifier of the Recommendation</p>"""
    after_last_updated_at: NotRequired["datetime.datetime"]
    """<p>After the last update of the Recommendation</p>"""
    before_last_updated_at: NotRequired["datetime.datetime"]
    """<p>Before the last update of the Recommendation</p>"""
    language: NotRequired[
        "capo_trustedadvisor.types.recommendation_language.RecommendationLanguage"
    ]
    """<p>The ISO 639-1 code for the language that you want your recommendations to appear in.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListRecommendationsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListRecommendationsRequest:
    out: ListRecommendationsRequest = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("type") is not None:
        import capo_trustedadvisor.types.recommendation_type

        out["type"] = capo_trustedadvisor.types.recommendation_type.deserialize_json(
            data["type"]
        )
    if data.get("status") is not None:
        import capo_trustedadvisor.types.recommendation_status

        out["status"] = (
            capo_trustedadvisor.types.recommendation_status.deserialize_json(
                data["status"]
            )
        )
    if data.get("pillar") is not None:
        import capo_trustedadvisor.types.recommendation_pillar

        out["pillar"] = (
            capo_trustedadvisor.types.recommendation_pillar.deserialize_json(
                data["pillar"]
            )
        )
    if data.get("awsService") is not None:
        out["aws_service"] = data["awsService"]
    if data.get("source") is not None:
        import capo_trustedadvisor.types.recommendation_source

        out["source"] = (
            capo_trustedadvisor.types.recommendation_source.deserialize_json(
                data["source"]
            )
        )
    if data.get("checkIdentifier") is not None:
        out["check_identifier"] = data["checkIdentifier"]
    if data.get("afterLastUpdatedAt") is not None:
        import capo_trustedadvisor.types._prelude.timestamp

        out["after_last_updated_at"] = (
            capo_trustedadvisor.types._prelude.timestamp.deserialize_json(
                data["afterLastUpdatedAt"]
            )
        )
    if data.get("beforeLastUpdatedAt") is not None:
        import capo_trustedadvisor.types._prelude.timestamp

        out["before_last_updated_at"] = (
            capo_trustedadvisor.types._prelude.timestamp.deserialize_json(
                data["beforeLastUpdatedAt"]
            )
        )
    if data.get("language") is not None:
        import capo_trustedadvisor.types.recommendation_language

        out["language"] = (
            capo_trustedadvisor.types.recommendation_language.deserialize_json(
                data["language"]
            )
        )
    return out
