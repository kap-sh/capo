"""Generated from Smithy shape ``com.amazonaws.ec2#UnsuccessfulItemList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.unsuccessful_item

UnsuccessfulItemList: TypeAlias = list[
    "capo_ec2.types.unsuccessful_item.UnsuccessfulItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UnsuccessfulItemList:
    import capo_ec2.types.unsuccessful_item

    out: UnsuccessfulItemList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.unsuccessful_item._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> UnsuccessfulItemList:
    import capo_ec2.types.unsuccessful_item

    out: UnsuccessfulItemList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.unsuccessful_item._deserialize_ec2_query(child))
    return out
