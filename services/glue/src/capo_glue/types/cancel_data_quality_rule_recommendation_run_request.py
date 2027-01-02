"""Generated from Smithy shape ``com.amazonaws.glue#CancelDataQualityRuleRecommendationRunRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_glue.types.hash_string


class CancelDataQualityRuleRecommendationRunRequest(TypedDict, closed=True):
    run_id: "capo_glue.types.hash_string.HashString"
    """<p>The unique run identifier associated with this run.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: CancelDataQualityRuleRecommendationRunRequest,
) -> dict:
    out: dict = {}
    out["RunId"] = value["run_id"]
    return out
