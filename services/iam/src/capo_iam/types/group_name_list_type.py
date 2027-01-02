"""Generated from Smithy shape ``com.amazonaws.iam#groupNameListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.group_name_type

groupNameListType: TypeAlias = list["capo_iam.types.group_name_type.groupNameType"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> groupNameListType:
    out: groupNameListType = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> groupNameListType:
    out: groupNameListType = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
