"""Generated from Smithy shape ``com.amazonaws.ec2#UserIdList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string

UserIdList: TypeAlias = list["capo_ec2.types.string.String"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> UserIdList:
    out: UserIdList = []
    for child in el.findall("item"):
        out.append(str(child.text or ""))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> UserIdList:
    out: UserIdList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
