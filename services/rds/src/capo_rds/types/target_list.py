"""Generated from Smithy shape ``com.amazonaws.rds#TargetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_target

TargetList: TypeAlias = list["capo_rds.types.db_proxy_target.DBProxyTarget"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TargetList:
    import capo_rds.types.db_proxy_target

    out: TargetList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.db_proxy_target._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TargetList:
    import capo_rds.types.db_proxy_target

    out: TargetList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_proxy_target._deserialize_query(child))
    return out
