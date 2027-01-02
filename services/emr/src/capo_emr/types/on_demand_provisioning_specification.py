"""Generated from Smithy shape ``com.amazonaws.emr#OnDemandProvisioningSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.on_demand_capacity_reservation_options
    import capo_emr.types.on_demand_provisioning_allocation_strategy


class OnDemandProvisioningSpecification(TypedDict, closed=True):
    allocation_strategy: NotRequired[
        "capo_emr.types.on_demand_provisioning_allocation_strategy.OnDemandProvisioningAllocationStrategy"
    ]
    """<p>Specifies the strategy to use in launching On-Demand instance fleets. Available options are <code>lowest-price</code> and <code>prioritized</code>. <code>lowest-price</code> specifies to launch the instances with the lowest price first, and <code>prioritized</code> specifies that Amazon EMR should launch the instances with the highest priority first. The default is <code>lowest-price</code>.</p>"""
    capacity_reservation_options: NotRequired[
        "capo_emr.types.on_demand_capacity_reservation_options.OnDemandCapacityReservationOptions"
    ]
    """<p>The launch specification for On-Demand instances in the instance fleet, which determines the allocation strategy.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OnDemandProvisioningSpecification) -> dict:
    out: dict = {}
    if "allocation_strategy" in value:
        import capo_emr.types.on_demand_provisioning_allocation_strategy

        out["AllocationStrategy"] = (
            capo_emr.types.on_demand_provisioning_allocation_strategy._serialize_aws_json_1_1(
                value["allocation_strategy"]
            )
        )
    if "capacity_reservation_options" in value:
        import capo_emr.types.on_demand_capacity_reservation_options

        out["CapacityReservationOptions"] = (
            capo_emr.types.on_demand_capacity_reservation_options._serialize_aws_json_1_1(
                value["capacity_reservation_options"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> OnDemandProvisioningSpecification:
    out: OnDemandProvisioningSpecification = {}  # type: ignore[typeddict-item]
    if data.get("AllocationStrategy") is not None:
        import capo_emr.types.on_demand_provisioning_allocation_strategy

        out["allocation_strategy"] = (
            capo_emr.types.on_demand_provisioning_allocation_strategy._deserialize_aws_json_1_1(
                data["AllocationStrategy"]
            )
        )
    if data.get("CapacityReservationOptions") is not None:
        import capo_emr.types.on_demand_capacity_reservation_options

        out["capacity_reservation_options"] = (
            capo_emr.types.on_demand_capacity_reservation_options._deserialize_aws_json_1_1(
                data["CapacityReservationOptions"]
            )
        )
    return out
