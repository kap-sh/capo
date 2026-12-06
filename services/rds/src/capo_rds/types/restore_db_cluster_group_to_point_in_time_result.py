"""Generated from Smithy shape ``com.amazonaws.rds#RestoreDBClusterGroupToPointInTimeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group


class RestoreDBClusterGroupToPointInTimeResult(TypedDict, closed=True):
    db_cluster_group: NotRequired["capo_rds.types.db_cluster_group.DBClusterGroup"]


# --- awsQuery ser/de ---
def serialize_query(
    value: RestoreDBClusterGroupToPointInTimeResult,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_cluster_group" in value:
        import capo_rds.types.db_cluster_group

        capo_rds.types.db_cluster_group.serialize_query(
            value["db_cluster_group"], pairs, f"{key_prefix}DBClusterGroup"
        )


def deserialize_query(el: Element) -> RestoreDBClusterGroupToPointInTimeResult:
    out: RestoreDBClusterGroupToPointInTimeResult = {}  # type: ignore[typeddict-item]
    child_db_cluster_group = el.find("DBClusterGroup")
    if child_db_cluster_group is not None:
        import capo_rds.types.db_cluster_group

        out["db_cluster_group"] = capo_rds.types.db_cluster_group.deserialize_query(
            child_db_cluster_group
        )
    return out
