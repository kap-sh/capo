"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteSnapshotCopyGrantMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string


class DeleteSnapshotCopyGrantMessage(TypedDict, closed=True):
    snapshot_copy_grant_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The name of the snapshot copy grant to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteSnapshotCopyGrantMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "snapshot_copy_grant_name" in value:
        pairs.append(
            (
                f"{key_prefix}SnapshotCopyGrantName",
                str(value["snapshot_copy_grant_name"]),
            )
        )
