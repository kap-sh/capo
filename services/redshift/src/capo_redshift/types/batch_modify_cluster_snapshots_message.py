"""Generated from Smithy shape ``com.amazonaws.redshift#BatchModifyClusterSnapshotsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.boolean
    import capo_redshift.types.integer_optional
    import capo_redshift.types.snapshot_identifier_list


class BatchModifyClusterSnapshotsMessage(TypedDict, closed=True):
    snapshot_identifier_list: NotRequired[
        "capo_redshift.types.snapshot_identifier_list.SnapshotIdentifierList"
    ]
    """<p>A list of snapshot identifiers you want to modify.</p>"""
    manual_snapshot_retention_period: NotRequired[
        "capo_redshift.types.integer_optional.IntegerOptional"
    ]
    """<p>The number of days that a manual snapshot is retained. If you specify the value -1, the manual snapshot is retained indefinitely.</p> <p>The number must be either -1 or an integer between 1 and 3,653.</p> <p>If you decrease the manual snapshot retention period from its current value, existing manual snapshots that fall outside of the new retention period will return an error. If you want to suppress the errors and delete the snapshots, use the force option. </p>"""
    force: NotRequired["capo_redshift.types.boolean.Boolean"]
    """<p>A boolean value indicating whether to override an exception if the retention period has passed. </p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BatchModifyClusterSnapshotsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "snapshot_identifier_list" in value:
        import capo_redshift.types.snapshot_identifier_list

        capo_redshift.types.snapshot_identifier_list._serialize_query(
            value["snapshot_identifier_list"],
            pairs,
            f"{key_prefix}SnapshotIdentifierList",
        )
    if "manual_snapshot_retention_period" in value:
        pairs.append(
            (
                f"{key_prefix}ManualSnapshotRetentionPeriod",
                str(value["manual_snapshot_retention_period"]),
            )
        )
    if "force" in value:
        pairs.append((f"{key_prefix}Force", "true" if value["force"] else "false"))
