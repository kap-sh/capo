"""Generated from Smithy shape ``com.amazonaws.iam#groupDetailListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.group_detail

groupDetailListType: TypeAlias = list["capo_iam.types.group_detail.GroupDetail"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> groupDetailListType:
    import capo_iam.types.group_detail

    out: groupDetailListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.group_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> groupDetailListType:
    import capo_iam.types.group_detail

    out: groupDetailListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.group_detail._deserialize_query(child))
    return out
