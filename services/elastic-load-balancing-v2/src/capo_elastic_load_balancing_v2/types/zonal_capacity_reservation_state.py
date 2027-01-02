"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ZonalCapacityReservationState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.capacity_reservation_status
    import capo_elastic_load_balancing_v2.types.capacity_units_double
    import capo_elastic_load_balancing_v2.types.zone_name


class ZonalCapacityReservationState(TypedDict, closed=True):
    state: NotRequired[
        "capo_elastic_load_balancing_v2.types.capacity_reservation_status.CapacityReservationStatus"
    ]
    """<p>The state of the capacity reservation.</p>"""
    availability_zone: NotRequired[
        "capo_elastic_load_balancing_v2.types.zone_name.ZoneName"
    ]
    """<p>Information about the Availability Zone.</p>"""
    effective_capacity_units: NotRequired[
        "capo_elastic_load_balancing_v2.types.capacity_units_double.CapacityUnitsDouble"
    ]
    """<p>The number of effective capacity units.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ZonalCapacityReservationState:
    out: ZonalCapacityReservationState = {}  # type: ignore[typeddict-item]
    child_state = el.find("State")
    if child_state is not None:
        import capo_elastic_load_balancing_v2.types.capacity_reservation_status

        out["state"] = (
            capo_elastic_load_balancing_v2.types.capacity_reservation_status._deserialize_query(
                child_state
            )
        )
    child_availability_zone = el.find("AvailabilityZone")
    if child_availability_zone is not None:
        out["availability_zone"] = str(child_availability_zone.text or "")
    child_effective_capacity_units = el.find("EffectiveCapacityUnits")
    if child_effective_capacity_units is not None:
        out["effective_capacity_units"] = float(
            child_effective_capacity_units.text or ""
        )
    return out
