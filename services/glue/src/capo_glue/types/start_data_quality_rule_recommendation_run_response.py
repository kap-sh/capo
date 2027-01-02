"""Generated from Smithy shape ``com.amazonaws.glue#StartDataQualityRuleRecommendationRunResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class StartDataQualityRuleRecommendationRunResponse(TypedDict, closed=True):
    run_id: NotRequired["capo_glue.types.hash_string.HashString"]
    """<p>The unique run identifier associated with this run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> StartDataQualityRuleRecommendationRunResponse:
    out: StartDataQualityRuleRecommendationRunResponse = {}  # type: ignore[typeddict-item]
    if data.get("RunId") is not None:
        out["run_id"] = data["RunId"]
    return out
