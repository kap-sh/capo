"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#RecommendationSet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.strategy
    import capo_migrationhubstrategy.types.target_destination
    import capo_migrationhubstrategy.types.transformation_tool


class RecommendationSet(TypedDict, closed=True):
    transformation_tool: NotRequired[
        "capo_migrationhubstrategy.types.transformation_tool.TransformationTool"
    ]
    """<p> The target destination for the recommendation set. </p>"""
    target_destination: NotRequired[
        "capo_migrationhubstrategy.types.target_destination.TargetDestination"
    ]
    """<p> The recommended target destination. </p>"""
    strategy: NotRequired["capo_migrationhubstrategy.types.strategy.Strategy"]
    """<p> The recommended strategy. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RecommendationSet:
    out: RecommendationSet = {}  # type: ignore[typeddict-item]
    if data.get("transformationTool") is not None:
        import capo_migrationhubstrategy.types.transformation_tool

        out["transformation_tool"] = (
            capo_migrationhubstrategy.types.transformation_tool._deserialize_json(
                data["transformationTool"]
            )
        )
    if data.get("targetDestination") is not None:
        out["target_destination"] = data["targetDestination"]
    if data.get("strategy") is not None:
        out["strategy"] = data["strategy"]
    return out
