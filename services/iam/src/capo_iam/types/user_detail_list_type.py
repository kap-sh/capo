"""Generated from Smithy shape ``com.amazonaws.iam#userDetailListType``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.user_detail

userDetailListType: TypeAlias = list["capo_iam.types.user_detail.UserDetail"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> userDetailListType:
    import capo_iam.types.user_detail

    out: userDetailListType = []
    for child in el.findall("member"):
        out.append(capo_iam.types.user_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> userDetailListType:
    import capo_iam.types.user_detail

    out: userDetailListType = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.user_detail._deserialize_query(child))
    return out
