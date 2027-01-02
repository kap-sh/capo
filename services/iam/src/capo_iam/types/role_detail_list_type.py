"""Generated from Smithy shape ``com.amazonaws.iam#roleDetailListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.role_detail

roleDetailListType: TypeAlias = list["capo_iam.types.role_detail.RoleDetail"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> roleDetailListType:
    import capo_iam.types.role_detail

    out: roleDetailListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.role_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> roleDetailListType:
    import capo_iam.types.role_detail

    out: roleDetailListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.role_detail._deserialize_query(child))
    return out
