"""Generated from Smithy shape ``com.amazonaws.costexplorer#CostCategoryProcessingStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.cost_category_status
    import capo_cost_explorer.types.cost_category_status_component


class CostCategoryProcessingStatus(TypedDict, closed=True):
    component: NotRequired[
        "capo_cost_explorer.types.cost_category_status_component.CostCategoryStatusComponent"
    ]
    """<p>The Cost Management product name of the applied status. </p>"""
    status: NotRequired[
        "capo_cost_explorer.types.cost_category_status.CostCategoryStatus"
    ]
    """<p>The process status for a specific cost category. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CostCategoryProcessingStatus:
    out: CostCategoryProcessingStatus = {}  # type: ignore[typeddict-item]
    if data.get("Component") is not None:
        import capo_cost_explorer.types.cost_category_status_component

        out["component"] = (
            capo_cost_explorer.types.cost_category_status_component._deserialize_aws_json_1_1(
                data["Component"]
            )
        )
    if data.get("Status") is not None:
        import capo_cost_explorer.types.cost_category_status

        out["status"] = (
            capo_cost_explorer.types.cost_category_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    return out
