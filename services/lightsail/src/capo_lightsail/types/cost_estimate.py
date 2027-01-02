"""Generated from Smithy shape ``com.amazonaws.lightsail#CostEstimate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.estimates_by_time
    import capo_lightsail.types.non_empty_string


class CostEstimate(TypedDict, closed=True):
    usage_type: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The types of usage that are included in the estimate, such as costs, usage, or data transfer.</p>"""
    results_by_time: NotRequired[
        "capo_lightsail.types.estimates_by_time.EstimatesByTime"
    ]
    """<p>The cost estimate result that's associated with a time period.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CostEstimate:
    out: CostEstimate = {}  # type: ignore[typeddict-item]
    if data.get("usageType") is not None:
        out["usage_type"] = data["usageType"]
    if data.get("resultsByTime") is not None:
        import capo_lightsail.types.estimates_by_time

        out["results_by_time"] = (
            capo_lightsail.types.estimates_by_time._deserialize_aws_json_1_1(
                data["resultsByTime"]
            )
        )
    return out
