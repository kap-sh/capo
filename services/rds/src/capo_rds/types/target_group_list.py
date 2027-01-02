"""Generated from Smithy shape ``com.amazonaws.rds#TargetGroupList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_proxy_target_group

TargetGroupList: TypeAlias = list[
    "capo_rds.types.db_proxy_target_group.DBProxyTargetGroup"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TargetGroupList:
    import capo_rds.types.db_proxy_target_group

    out: TargetGroupList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.db_proxy_target_group._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TargetGroupList:
    import capo_rds.types.db_proxy_target_group

    out: TargetGroupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_proxy_target_group._deserialize_query(child))
    return out


def _redact_sensitive(value: TargetGroupList) -> list[Any]:
    import capo_rds.types.db_proxy_target_group

    return [
        capo_rds.types.db_proxy_target_group._redact_sensitive(item) for item in value
    ]
