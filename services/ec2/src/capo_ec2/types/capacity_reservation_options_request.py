"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationOptionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.fleet_capacity_reservation_usage_strategy


class CapacityReservationOptionsRequest(TypedDict, closed=True):
    usage_strategy: NotRequired[
        "capo_ec2.types.fleet_capacity_reservation_usage_strategy.FleetCapacityReservationUsageStrategy"
    ]
    """<p>Indicates whether to use unused Capacity Reservations for fulfilling On-Demand capacity.</p> <p>If you specify <code>use-capacity-reservations-first</code>, the fleet uses unused Capacity Reservations to fulfill On-Demand capacity up to the target On-Demand capacity. If multiple instance pools have unused Capacity Reservations, the On-Demand allocation strategy (<code>lowest-price</code> or <code>prioritized</code>) is applied. If the number of unused Capacity Reservations is less than the On-Demand target capacity, the remaining On-Demand target capacity is launched according to the On-Demand allocation strategy (<code>lowest-price</code> or <code>prioritized</code>).</p> <p>If you do not specify a value, the fleet fulfils the On-Demand capacity according to the chosen On-Demand allocation strategy.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CapacityReservationOptionsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "usage_strategy" in value:
        import capo_ec2.types.fleet_capacity_reservation_usage_strategy

        capo_ec2.types.fleet_capacity_reservation_usage_strategy._serialize_ec2_query(
            value["usage_strategy"], pairs, f"{key_prefix}UsageStrategy"
        )
