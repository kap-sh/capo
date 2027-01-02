"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#StrategyOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.boolean
    import capo_migrationhubstrategy.types.strategy
    import capo_migrationhubstrategy.types.target_destination
    import capo_migrationhubstrategy.types.transformation_tool_name


class StrategyOption(TypedDict, closed=True):
    strategy: NotRequired["capo_migrationhubstrategy.types.strategy.Strategy"]
    """<p> Type of transformation. For example, Rehost, Replatform, and so on. </p>"""
    tool_name: NotRequired[
        "capo_migrationhubstrategy.types.transformation_tool_name.TransformationToolName"
    ]
    """<p> The name of the tool that can be used to transform an application component using this strategy. </p>"""
    target_destination: NotRequired[
        "capo_migrationhubstrategy.types.target_destination.TargetDestination"
    ]
    """<p> Destination information about where the application component can migrate to. For example, <code>EC2</code>, <code>ECS</code>, and so on. </p>"""
    is_preferred: NotRequired["capo_migrationhubstrategy.types.boolean.Boolean"]
    """<p> Indicates if a specific strategy is preferred for the application component. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StrategyOption) -> dict:
    out: dict = {}
    if "strategy" in value:
        out["strategy"] = value["strategy"]
    if "tool_name" in value:
        out["toolName"] = value["tool_name"]
    if "target_destination" in value:
        out["targetDestination"] = value["target_destination"]
    if "is_preferred" in value:
        out["isPreferred"] = value["is_preferred"]
    return out
