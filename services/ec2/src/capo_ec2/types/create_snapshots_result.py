"""Generated from Smithy shape ``com.amazonaws.ec2#CreateSnapshotsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.snapshot_set


class CreateSnapshotsResult(TypedDict, closed=True):
    snapshots: NotRequired["capo_ec2.types.snapshot_set.SnapshotSet"]
    """<p>List of snapshots.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CreateSnapshotsResult:
    out: CreateSnapshotsResult = {}  # type: ignore[typeddict-item]
    child_snapshots = el.find("snapshotSet")
    if child_snapshots is not None:
        import capo_ec2.types.snapshot_set

        out["snapshots"] = capo_ec2.types.snapshot_set._deserialize_ec2_query(
            child_snapshots
        )
    return out
