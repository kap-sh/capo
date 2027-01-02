"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourceBudgetEstimate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.cost_estimates
    import capo_lightsail.types.iso_date
    import capo_lightsail.types.resource_name
    import capo_lightsail.types.resource_type


class ResourceBudgetEstimate(TypedDict, closed=True):
    resource_name: NotRequired["capo_lightsail.types.resource_name.ResourceName"]
    """<p>The resource name.</p>"""
    resource_type: NotRequired["capo_lightsail.types.resource_type.ResourceType"]
    """<p>The type of resource the budget will track.</p>"""
    cost_estimates: NotRequired["capo_lightsail.types.cost_estimates.CostEstimates"]
    """<p>The cost estimate for the specified budget.</p>"""
    start_time: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The estimate start time.</p>"""
    end_time: NotRequired["capo_lightsail.types.iso_date.IsoDate"]
    """<p>The estimate end time.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceBudgetEstimate:
    out: ResourceBudgetEstimate = {}  # type: ignore[typeddict-item]
    if data.get("resourceName") is not None:
        out["resource_name"] = data["resourceName"]
    if data.get("resourceType") is not None:
        import capo_lightsail.types.resource_type

        out["resource_type"] = (
            capo_lightsail.types.resource_type._deserialize_aws_json_1_1(
                data["resourceType"]
            )
        )
    if data.get("costEstimates") is not None:
        import capo_lightsail.types.cost_estimates

        out["cost_estimates"] = (
            capo_lightsail.types.cost_estimates._deserialize_aws_json_1_1(
                data["costEstimates"]
            )
        )
    if data.get("startTime") is not None:
        import capo_lightsail.types.iso_date

        out["start_time"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_lightsail.types.iso_date

        out["end_time"] = capo_lightsail.types.iso_date._deserialize_aws_json_1_1(
            data["endTime"]
        )
    return out
