"""Generated from Smithy shape ``com.amazonaws.costexplorer#AnalysisDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.savings_plans_purchase_analysis_details


class AnalysisDetails(TypedDict, closed=True):
    savings_plans_purchase_analysis_details: NotRequired[
        "capo_cost_explorer.types.savings_plans_purchase_analysis_details.SavingsPlansPurchaseAnalysisDetails"
    ]
    """<p>Details about the Savings Plans purchase analysis.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AnalysisDetails:
    out: AnalysisDetails = {}  # type: ignore[typeddict-item]
    if data.get("SavingsPlansPurchaseAnalysisDetails") is not None:
        import capo_cost_explorer.types.savings_plans_purchase_analysis_details

        out["savings_plans_purchase_analysis_details"] = (
            capo_cost_explorer.types.savings_plans_purchase_analysis_details._deserialize_aws_json_1_1(
                data["SavingsPlansPurchaseAnalysisDetails"]
            )
        )
    return out
