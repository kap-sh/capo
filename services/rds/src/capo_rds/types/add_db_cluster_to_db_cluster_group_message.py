"""Generated from Smithy shape ``com.amazonaws.rds#AddDBClusterToDBClusterGroupMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.db_cluster_group_identifier
    import capo_rds.types.integer_optional
    import capo_rds.types.string


class AddDBClusterToDBClusterGroupMessage(TypedDict, closed=True):
    db_cluster_group_identifier: (
        "capo_rds.types.db_cluster_group_identifier.DBClusterGroupIdentifier"
    )
    """<p>The identifier of the DB cluster group to add the DB cluster to.</p>"""
    db_cluster_identifier: "capo_rds.types.string.String"
    """<p>The identifier of the DB cluster to add to the DB cluster group.</p>"""
    db_cluster_group_upgrade_wave: NotRequired[
        "capo_rds.types.integer_optional.IntegerOptional"
    ]
    """<p>The upgrade wave to assign to the DB cluster in the DB cluster group. When the DB cluster group is upgraded, Amazon RDS upgrades its member DB clusters in waves, in ascending order of wave number. To change the wave later, use <code>ModifyDBCluster</code>.</p> <p>Default: <code>1</code> </p> <p>Constraints: Must be a value from 1 to 10.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddDBClusterToDBClusterGroupMessage,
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
    if "db_cluster_group_upgrade_wave" in value:
        pairs.append(
            (
                f"{key_prefix}DBClusterGroupUpgradeWave",
                str(value["db_cluster_group_upgrade_wave"]),
            )
        )
