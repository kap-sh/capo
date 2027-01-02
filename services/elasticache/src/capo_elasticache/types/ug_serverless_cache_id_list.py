"""Generated from Smithy shape ``com.amazonaws.elasticache#UGServerlessCacheIdList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.string

UGServerlessCacheIdList: TypeAlias = list["capo_elasticache.types.string.String"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UGServerlessCacheIdList:
    out: UGServerlessCacheIdList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> UGServerlessCacheIdList:
    out: UGServerlessCacheIdList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out
