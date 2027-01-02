"""Generated from Smithy shape ``com.amazonaws.iam#groupListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.group

groupListType: TypeAlias = list["capo_iam.types.group.Group"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> groupListType:
    import capo_iam.types.group

    out: groupListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> groupListType:
    import capo_iam.types.group

    out: groupListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.group._deserialize_query(child))
    return out
