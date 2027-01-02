"""Generated from Smithy shape ``com.amazonaws.ec2#MovingAddressStatusSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.moving_address_status

MovingAddressStatusSet: TypeAlias = list[
    "capo_ec2.types.moving_address_status.MovingAddressStatus"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> MovingAddressStatusSet:
    import capo_ec2.types.moving_address_status

    out: MovingAddressStatusSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.moving_address_status._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> MovingAddressStatusSet:
    import capo_ec2.types.moving_address_status

    out: MovingAddressStatusSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.moving_address_status._deserialize_ec2_query(child))
    return out
