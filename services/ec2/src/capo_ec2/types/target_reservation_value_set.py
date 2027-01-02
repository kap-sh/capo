"""Generated from Smithy shape ``com.amazonaws.ec2#TargetReservationValueSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.target_reservation_value

TargetReservationValueSet: TypeAlias = list[
    "capo_ec2.types.target_reservation_value.TargetReservationValue"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> TargetReservationValueSet:
    import capo_ec2.types.target_reservation_value

    out: TargetReservationValueSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.target_reservation_value._deserialize_ec2_query(child)
        )
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> TargetReservationValueSet:
    import capo_ec2.types.target_reservation_value

    out: TargetReservationValueSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.target_reservation_value._deserialize_ec2_query(child)
        )
    return out
