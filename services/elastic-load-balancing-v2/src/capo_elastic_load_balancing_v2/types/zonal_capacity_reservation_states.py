"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ZonalCapacityReservationStates``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_state

ZonalCapacityReservationStates: TypeAlias = list[
    "capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_state.ZonalCapacityReservationState"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ZonalCapacityReservationStates:
    import capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_state

    out: ZonalCapacityReservationStates = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_state._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> ZonalCapacityReservationStates:
    import capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_state

    out: ZonalCapacityReservationStates = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_load_balancing_v2.types.zonal_capacity_reservation_state._deserialize_query(
                child
            )
        )
    return out
