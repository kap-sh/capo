"""Generated from Smithy shape ``com.amazonaws.costexplorer#EC2ResourceDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cost_explorer.types.generic_string


class EC2ResourceDetails(TypedDict, closed=True):
    hourly_on_demand_rate: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The hourly public On-Demand rate for the instance type.</p>"""
    instance_type: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The type of Amazon Web Services instance.</p>"""
    platform: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The platform of the Amazon Web Services instance. The platform is the specific combination of operating system, license model, and software on an instance.</p>"""
    region: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The Amazon Web Services Region of the instance.</p>"""
    sku: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The SKU of the product.</p>"""
    memory: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The memory capacity of the Amazon Web Services instance.</p>"""
    network_performance: NotRequired[
        "capo_cost_explorer.types.generic_string.GenericString"
    ]
    """<p>The network performance capacity of the Amazon Web Services instance.</p>"""
    storage: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The disk storage of the Amazon Web Services instance. This doesn't include EBS storage.</p>"""
    vcpu: NotRequired["capo_cost_explorer.types.generic_string.GenericString"]
    """<p>The number of VCPU cores in the Amazon Web Services instance type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EC2ResourceDetails:
    out: EC2ResourceDetails = {}  # type: ignore[typeddict-item]
    if data.get("HourlyOnDemandRate") is not None:
        out["hourly_on_demand_rate"] = data["HourlyOnDemandRate"]
    if data.get("InstanceType") is not None:
        out["instance_type"] = data["InstanceType"]
    if data.get("Platform") is not None:
        out["platform"] = data["Platform"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("Sku") is not None:
        out["sku"] = data["Sku"]
    if data.get("Memory") is not None:
        out["memory"] = data["Memory"]
    if data.get("NetworkPerformance") is not None:
        out["network_performance"] = data["NetworkPerformance"]
    if data.get("Storage") is not None:
        out["storage"] = data["Storage"]
    if data.get("Vcpu") is not None:
        out["vcpu"] = data["Vcpu"]
    return out
