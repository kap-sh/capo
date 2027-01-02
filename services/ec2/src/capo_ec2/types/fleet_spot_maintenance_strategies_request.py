"""Generated from Smithy shape ``com.amazonaws.ec2#FleetSpotMaintenanceStrategiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.fleet_spot_capacity_rebalance_request


class FleetSpotMaintenanceStrategiesRequest(TypedDict, closed=True):
    capacity_rebalance: NotRequired[
        "capo_ec2.types.fleet_spot_capacity_rebalance_request.FleetSpotCapacityRebalanceRequest"
    ]
    """<p>The strategy to use when Amazon EC2 emits a signal that your Spot Instance is at an elevated risk of being interrupted.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FleetSpotMaintenanceStrategiesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "capacity_rebalance" in value:
        import capo_ec2.types.fleet_spot_capacity_rebalance_request

        capo_ec2.types.fleet_spot_capacity_rebalance_request._serialize_ec2_query(
            value["capacity_rebalance"], pairs, f"{key_prefix}CapacityRebalance"
        )
