"""Generated from Smithy shape ``com.amazonaws.elasticache#UserIdList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.user_id

UserIdList: TypeAlias = list["capo_elasticache.types.user_id.UserId"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UserIdList:
    out: UserIdList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> UserIdList:
    out: UserIdList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
