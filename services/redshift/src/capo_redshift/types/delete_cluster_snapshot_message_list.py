"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteClusterSnapshotMessageList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_redshift.types.delete_cluster_snapshot_message

DeleteClusterSnapshotMessageList: TypeAlias = list[
    "capo_redshift.types.delete_cluster_snapshot_message.DeleteClusterSnapshotMessage"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteClusterSnapshotMessageList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.delete_cluster_snapshot_message

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.delete_cluster_snapshot_message._serialize_query(
            item, pairs, f"{prefix}.DeleteClusterSnapshotMessage.{n}"
        )


def _serialize_query_flat(
    value: DeleteClusterSnapshotMessageList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_redshift.types.delete_cluster_snapshot_message

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_redshift.types.delete_cluster_snapshot_message._serialize_query(
            item, pairs, f"{prefix}.{n}"
        )
