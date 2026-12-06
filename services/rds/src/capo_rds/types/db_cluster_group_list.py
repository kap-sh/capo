"""Generated from Smithy shape ``com.amazonaws.rds#DBClusterGroupList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group

DBClusterGroupList: TypeAlias = list["capo_rds.types.db_cluster_group.DBClusterGroup"]


# --- awsQuery ser/de ---
def serialize_query(
    value: DBClusterGroupList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group.serialize_query(
            item, pairs, f"{prefix}.DBClusterGroup.{n}"
        )


def deserialize_query(el: Element) -> DBClusterGroupList:
    import capo_rds.types.db_cluster_group

    out: DBClusterGroupList = []
    for child in el.findall("DBClusterGroup"):
        out.append(capo_rds.types.db_cluster_group.deserialize_query(child))
    return out


def serialize_query_flat(
    value: DBClusterGroupList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_rds.types.db_cluster_group

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_rds.types.db_cluster_group.serialize_query(item, pairs, f"{prefix}.{n}")


def deserialize_query_flat(parent: Element, tag: str) -> DBClusterGroupList:
    import capo_rds.types.db_cluster_group

    out: DBClusterGroupList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.db_cluster_group.deserialize_query(child))
    return out
