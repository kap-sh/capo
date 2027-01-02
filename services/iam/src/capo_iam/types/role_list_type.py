"""Generated from Smithy shape ``com.amazonaws.iam#roleListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.role

roleListType: TypeAlias = list["capo_iam.types.role.Role"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> roleListType:
    import capo_iam.types.role

    out: roleListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.role._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> roleListType:
    import capo_iam.types.role

    out: roleListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.role._deserialize_query(child))
    return out
