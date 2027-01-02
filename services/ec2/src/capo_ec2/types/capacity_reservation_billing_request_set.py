"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityReservationBillingRequestSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_reservation_billing_request

CapacityReservationBillingRequestSet: TypeAlias = list[
    "capo_ec2.types.capacity_reservation_billing_request.CapacityReservationBillingRequest"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CapacityReservationBillingRequestSet:
    import capo_ec2.types.capacity_reservation_billing_request

    out: CapacityReservationBillingRequestSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.capacity_reservation_billing_request._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> CapacityReservationBillingRequestSet:
    import capo_ec2.types.capacity_reservation_billing_request

    out: CapacityReservationBillingRequestSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.capacity_reservation_billing_request._deserialize_ec2_query(
                child
            )
        )
    return out
