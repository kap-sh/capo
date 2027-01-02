"""Generated from Smithy shape ``com.amazonaws.iam#userListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.user

userListType: TypeAlias = list["capo_iam.types.user.User"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> userListType:
    import capo_iam.types.user

    out: userListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.user._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> userListType:
    import capo_iam.types.user

    out: userListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.user._deserialize_query(child))
    return out
