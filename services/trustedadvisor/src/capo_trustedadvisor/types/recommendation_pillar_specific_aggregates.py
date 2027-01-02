"""Generated from Smithy shape ``com.amazonaws.trustedadvisor#RecommendationPillarSpecificAggregates``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_trustedadvisor.types.recommendation_cost_optimizing_aggregates


class RecommendationPillarSpecificAggregates(TypedDict, closed=True):
    cost_optimizing: NotRequired[
        "capo_trustedadvisor.types.recommendation_cost_optimizing_aggregates.RecommendationCostOptimizingAggregates"
    ]
    """<p>Cost optimizing aggregates</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationPillarSpecificAggregates:
    out: RecommendationPillarSpecificAggregates = {}  # type: ignore[typeddict-item]
    if data.get("costOptimizing") is not None:
        import capo_trustedadvisor.types.recommendation_cost_optimizing_aggregates

        out["cost_optimizing"] = (
            capo_trustedadvisor.types.recommendation_cost_optimizing_aggregates._deserialize_json(
                data["costOptimizing"]
            )
        )
    return out
