"""Generated from Smithy shape ``com.amazonaws.rds#DescribeDBSnapshotAttributesMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rds.types.string


class DescribeDBSnapshotAttributesMessage(TypedDict, closed=True):
    db_snapshot_identifier: NotRequired["capo_rds.types.string.String"]
    """<p>The identifier for the DB snapshot to describe the attributes for.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeDBSnapshotAttributesMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "db_snapshot_identifier" in value:
        pairs.append(
            (f"{key_prefix}DBSnapshotIdentifier", str(value["db_snapshot_identifier"]))
        )
