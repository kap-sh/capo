"""Generated from Smithy shape ``com.amazonaws.ec2#CoipPoolSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.coip_pool

CoipPoolSet: TypeAlias = list["capo_ec2.types.coip_pool.CoipPool"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CoipPoolSet:
    import capo_ec2.types.coip_pool

    out: CoipPoolSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.coip_pool._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> CoipPoolSet:
    import capo_ec2.types.coip_pool

    out: CoipPoolSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.coip_pool._deserialize_ec2_query(child))
    return out
