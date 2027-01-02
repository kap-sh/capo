"""Generated from Smithy shape ``com.amazonaws.securityhub#GetRecommendedPolicyV2Response``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.next_token
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.recommendation_error
    import capo_securityhub.types.recommendation_status
    import capo_securityhub.types.recommendation_steps
    import capo_securityhub.types.recommendation_type


class GetRecommendedPolicyV2Response(TypedDict, closed=True):
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p>The pagination token to use to request the next page of results.</p>"""
    recommendation_type: NotRequired[
        "capo_securityhub.types.recommendation_type.RecommendationType"
    ]
    """<p>The type of recommendation for the finding.</p>"""
    recommendation_steps: NotRequired[
        "capo_securityhub.types.recommendation_steps.RecommendationSteps"
    ]
    """<p>The recommended steps to take to resolve the finding.</p>"""
    error: NotRequired[
        "capo_securityhub.types.recommendation_error.RecommendationError"
    ]
    """<p>Detailed information for a <code>FAILED</code> retrieval status.</p>"""
    status: NotRequired[
        "capo_securityhub.types.recommendation_status.RecommendationStatus"
    ]
    """<p>The current status of the recommended policy retrieval.</p>"""
    resource_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the resource of the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetRecommendedPolicyV2Response:
    out: GetRecommendedPolicyV2Response = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RecommendationType") is not None:
        import capo_securityhub.types.recommendation_type

        out["recommendation_type"] = (
            capo_securityhub.types.recommendation_type._deserialize_json(
                data["RecommendationType"]
            )
        )
    if data.get("RecommendationSteps") is not None:
        import capo_securityhub.types.recommendation_steps

        out["recommendation_steps"] = (
            capo_securityhub.types.recommendation_steps._deserialize_json(
                data["RecommendationSteps"]
            )
        )
    if data.get("Error") is not None:
        import capo_securityhub.types.recommendation_error

        out["error"] = capo_securityhub.types.recommendation_error._deserialize_json(
            data["Error"]
        )
    if data.get("Status") is not None:
        import capo_securityhub.types.recommendation_status

        out["status"] = capo_securityhub.types.recommendation_status._deserialize_json(
            data["Status"]
        )
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    return out
