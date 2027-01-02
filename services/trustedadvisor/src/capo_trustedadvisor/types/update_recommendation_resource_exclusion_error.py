"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#UpdateRecommendationResourceExclusionError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_resource_arn


class UpdateRecommendationResourceExclusionError(TypedDict, closed=True):
    arn: NotRequired[
        "capo_trustedadvisor.types.recommendation_resource_arn.RecommendationResourceArn"
    ]
    """<p>The ARN of the Recommendation Resource</p>"""
    error_code: NotRequired["str"]
    """<p>The error code</p>"""
    error_message: NotRequired["str"]
    """<p>The error message</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateRecommendationResourceExclusionError:
    out: UpdateRecommendationResourceExclusionError = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("errorCode") is not None:
        out["error_code"] = data["errorCode"]
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
