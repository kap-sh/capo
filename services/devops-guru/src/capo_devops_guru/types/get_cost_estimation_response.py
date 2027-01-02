"""Generated from Smithy shape ``com.amazonaws.devopsguru#GetCostEstimationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_guru.types.cost
    import capo_devops_guru.types.cost_estimation_resource_collection_filter
    import capo_devops_guru.types.cost_estimation_status
    import capo_devops_guru.types.cost_estimation_time_range
    import capo_devops_guru.types.service_resource_costs
    import capo_devops_guru.types.uuid_next_token


class GetCostEstimationResponse(TypedDict, closed=True):
    resource_collection: NotRequired[
        "capo_devops_guru.types.cost_estimation_resource_collection_filter.CostEstimationResourceCollectionFilter"
    ]
    """<p>The collection of the Amazon Web Services resources used to create your monthly DevOps Guru cost estimate.</p>"""
    status: NotRequired[
        "capo_devops_guru.types.cost_estimation_status.CostEstimationStatus"
    ]
    """<p>The status of creating this cost estimate. If it's still in progress, the status <code>ONGOING</code> is returned. If it is finished, the status <code>COMPLETED</code> is returned.</p>"""
    costs: NotRequired[
        "capo_devops_guru.types.service_resource_costs.ServiceResourceCosts"
    ]
    """<p>An array of <code>ResourceCost</code> objects that each contains details about the monthly cost estimate to analyze one of your Amazon Web Services resources.</p>"""
    time_range: NotRequired[
        "capo_devops_guru.types.cost_estimation_time_range.CostEstimationTimeRange"
    ]
    """<p>The start and end time of the cost estimation.</p>"""
    total_cost: "capo_devops_guru.types.cost.Cost"
    """<p>The estimated monthly cost to analyze the Amazon Web Services resources. This value is the sum of the estimated costs to analyze each resource in the <code>Costs</code> object in this response.</p>"""
    next_token: NotRequired["capo_devops_guru.types.uuid_next_token.UuidNextToken"]
    """<p>The pagination token to use to retrieve the next page of results for this operation. If there are no more pages, this value is null.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetCostEstimationResponse:
    out: GetCostEstimationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ResourceCollection") is not None:
        import capo_devops_guru.types.cost_estimation_resource_collection_filter

        out["resource_collection"] = (
            capo_devops_guru.types.cost_estimation_resource_collection_filter._deserialize_json(
                data["ResourceCollection"]
            )
        )
    if data.get("Status") is not None:
        import capo_devops_guru.types.cost_estimation_status

        out["status"] = capo_devops_guru.types.cost_estimation_status._deserialize_json(
            data["Status"]
        )
    if data.get("Costs") is not None:
        import capo_devops_guru.types.service_resource_costs

        out["costs"] = capo_devops_guru.types.service_resource_costs._deserialize_json(
            data["Costs"]
        )
    if data.get("TimeRange") is not None:
        import capo_devops_guru.types.cost_estimation_time_range

        out["time_range"] = (
            capo_devops_guru.types.cost_estimation_time_range._deserialize_json(
                data["TimeRange"]
            )
        )
    if data.get("TotalCost") is not None:
        out["total_cost"] = float(data["TotalCost"])
    else:
        out["total_cost"] = 0
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
