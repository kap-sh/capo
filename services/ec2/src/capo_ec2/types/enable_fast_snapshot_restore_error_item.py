"""Generated from Smithy shape ``com.amazonaws.ec2#EnableFastSnapshotRestoreErrorItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.enable_fast_snapshot_restore_state_error_set
    import capo_ec2.types.string


class EnableFastSnapshotRestoreErrorItem(TypedDict, closed=True):
    snapshot_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the snapshot.</p>"""
    fast_snapshot_restore_state_errors: NotRequired[
        "capo_ec2.types.enable_fast_snapshot_restore_state_error_set.EnableFastSnapshotRestoreStateErrorSet"
    ]
    """<p>The errors.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EnableFastSnapshotRestoreErrorItem:
    out: EnableFastSnapshotRestoreErrorItem = {}  # type: ignore[typeddict-item]
    child_snapshot_id = el.find("snapshotId")
    if child_snapshot_id is not None:
        out["snapshot_id"] = str(child_snapshot_id.text or "")
    child_fast_snapshot_restore_state_errors = el.find(
        "fastSnapshotRestoreStateErrorSet"
    )
    if child_fast_snapshot_restore_state_errors is not None:
        import capo_ec2.types.enable_fast_snapshot_restore_state_error_set

        out["fast_snapshot_restore_state_errors"] = (
            capo_ec2.types.enable_fast_snapshot_restore_state_error_set._deserialize_ec2_query(
                child_fast_snapshot_restore_state_errors
            )
        )
    return out
