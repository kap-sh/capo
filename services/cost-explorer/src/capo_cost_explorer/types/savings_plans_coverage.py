"""Generated from Smithy shape ``com.amazonaws.costexplorer#SavingsPlansCoverage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.attributes
    import capo_cost_explorer.types.date_interval
    import capo_cost_explorer.types.savings_plans_coverage_data


class SavingsPlansCoverage(TypedDict, closed=True):
    attributes: NotRequired["capo_cost_explorer.types.attributes.Attributes"]
    """<p>The attribute that applies to a specific <code>Dimension</code>.</p>"""
    coverage: NotRequired[
        "capo_cost_explorer.types.savings_plans_coverage_data.SavingsPlansCoverageData"
    ]
    """<p>The amount of Savings Plans eligible usage that the Savings Plans covered.</p>"""
    time_period: NotRequired["capo_cost_explorer.types.date_interval.DateInterval"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SavingsPlansCoverage:
    out: SavingsPlansCoverage = {}  # type: ignore[typeddict-item]
    if data.get("Attributes") is not None:
        import capo_cost_explorer.types.attributes

        out["attributes"] = (
            capo_cost_explorer.types.attributes._deserialize_aws_json_1_1(
                data["Attributes"]
            )
        )
    if data.get("Coverage") is not None:
        import capo_cost_explorer.types.savings_plans_coverage_data

        out["coverage"] = (
            capo_cost_explorer.types.savings_plans_coverage_data._deserialize_aws_json_1_1(
                data["Coverage"]
            )
        )
    if data.get("TimePeriod") is not None:
        import capo_cost_explorer.types.date_interval

        out["time_period"] = (
            capo_cost_explorer.types.date_interval._deserialize_aws_json_1_1(
                data["TimePeriod"]
            )
        )
    return out
