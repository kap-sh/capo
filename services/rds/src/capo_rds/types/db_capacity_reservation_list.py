"""Generated from Smithy shape ``com.amazonaws.rds#DBCapacityReservationList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_capacity_reservation

DBCapacityReservationList: TypeAlias = list[
    "capo_rds.types.db_capacity_reservation.DBCapacityReservation"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DBCapacityReservationList:
    import capo_rds.types.db_capacity_reservation

    out: DBCapacityReservationList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.db_capacity_reservation._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> DBCapacityReservationList:
    import capo_rds.types.db_capacity_reservation

    out: DBCapacityReservationList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_capacity_reservation._deserialize_query(child))
    return out
