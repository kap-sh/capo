"""Generated from Smithy shape ``com.amazonaws.redshift#BatchDeleteClusterSnapshotsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.delete_cluster_snapshot_message_list


class BatchDeleteClusterSnapshotsRequest(TypedDict, closed=True):
    identifiers: NotRequired[
        "capo_redshift.types.delete_cluster_snapshot_message_list.DeleteClusterSnapshotMessageList"
    ]
    """<p>A list of identifiers for the snapshots that you want to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: BatchDeleteClusterSnapshotsRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "identifiers" in value:
        import capo_redshift.types.delete_cluster_snapshot_message_list

        capo_redshift.types.delete_cluster_snapshot_message_list._serialize_query(
            value["identifiers"], pairs, f"{key_prefix}Identifiers"
        )
