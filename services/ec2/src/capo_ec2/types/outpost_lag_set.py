"""Generated from Smithy shape ``com.amazonaws.ec2#OutpostLagSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.outpost_lag

OutpostLagSet: TypeAlias = list["capo_ec2.types.outpost_lag.OutpostLag"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> OutpostLagSet:
    import capo_ec2.types.outpost_lag

    out: OutpostLagSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.outpost_lag._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> OutpostLagSet:
    import capo_ec2.types.outpost_lag

    out: OutpostLagSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.outpost_lag._deserialize_ec2_query(child))
    return out
