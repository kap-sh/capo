"""Generated from Smithy shape ``com.amazonaws.rds#ReservedDBInstancesOfferingList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.reserved_db_instances_offering

ReservedDBInstancesOfferingList: TypeAlias = list[
    "capo_rds.types.reserved_db_instances_offering.ReservedDBInstancesOffering"
]


# --- awsQuery ser/de ---
def deserialize_query(el: Element) -> ReservedDBInstancesOfferingList:
    import capo_rds.types.reserved_db_instances_offering

    out: ReservedDBInstancesOfferingList = []
    for child in el.findall("ReservedDBInstancesOffering"):
        out.append(
            capo_rds.types.reserved_db_instances_offering.deserialize_query(child)
        )
    return out


def deserialize_query_flat(
    parent: Element, tag: str
) -> ReservedDBInstancesOfferingList:
    import capo_rds.types.reserved_db_instances_offering

    out: ReservedDBInstancesOfferingList = []
    for child in parent.findall(tag):
        out.append(
            capo_rds.types.reserved_db_instances_offering.deserialize_query(child)
        )
    return out
