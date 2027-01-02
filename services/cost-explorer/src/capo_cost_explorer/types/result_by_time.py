"""Generated from Smithy shape ``com.amazonaws.costexplorer#ResultByTime``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.estimated
    import capo_cost_explorer.types.groups
    import capo_cost_explorer.types.metrics


class ResultByTime(TypedDict, closed=True):
    time_period: NotRequired["capo_cost_explorer.types.date_interval.DateInterval"]
    """<p>The time period that the result covers.</p>"""
    total: NotRequired["capo_cost_explorer.types.metrics.Metrics"]
    """<p>The total amount of cost or usage accrued during the time period.</p>"""
    groups: NotRequired["capo_cost_explorer.types.groups.Groups"]
    """<p>The groups that this time period includes.</p>"""
    estimated: "capo_cost_explorer.types.estimated.Estimated"
    """<p>Determines whether the result is estimated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResultByTime:
    out: ResultByTime = {}  # type: ignore[typeddict-item]
    if data.get("TimePeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["time_period"] = (
            capo_cost_explorer.types.date_interval._deserialize_aws_json_1_1(
                data["TimePeriod"]
            )
        )
    if data.get("Total") is not None:
        import capo_cost_explorer.types.metrics

        out["total"] = capo_cost_explorer.types.metrics._deserialize_aws_json_1_1(
            data["Total"]
        )
    if data.get("Groups") is not None:
        import capo_cost_explorer.types.groups

        out["groups"] = capo_cost_explorer.types.groups._deserialize_aws_json_1_1(
            data["Groups"]
        )
    if data.get("Estimated") is not None:
        out["estimated"] = data["Estimated"]
    else:
        out["estimated"] = False
    return out
