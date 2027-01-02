"""Generated from Smithy shape ``com.amazonaws.rds#RemoveDBClusterFromDBClusterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.string


class RemoveDBClusterFromDBClusterGroupMessage(TypedDict, closed=True):
    db_cluster_group_identifier: (
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    )
    """<p>The identifier of the DB cluster group to remove the DB cluster from.</p>"""
    db_cluster_identifier: "capo_rds.types.string.String"
    """<p>The identifier of the DB cluster to remove from the DB cluster group.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveDBClusterFromDBClusterGroupMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append(
        (
            f"{key_prefix}DBClusterGroupIdentifier",
            str(value["db_cluster_group_identifier"]),
        )
    )
    pairs.append(
        (f"{key_prefix}DBClusterIdentifier", str(value["db_cluster_identifier"]))
    )
