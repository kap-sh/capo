"""Generated from Smithy shape ``com.amazonaws.ec2#EnableFastSnapshotRestoresResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.enable_fast_snapshot_restore_error_set
    import capo_ec2.types.enable_fast_snapshot_restore_success_set


class EnableFastSnapshotRestoresResult(TypedDict, closed=True):
    successful: NotRequired[
        "capo_ec2.types.enable_fast_snapshot_restore_success_set.EnableFastSnapshotRestoreSuccessSet"
    ]
    """<p>Information about the snapshots for which fast snapshot restores were successfully enabled.</p>"""
    unsuccessful: NotRequired[
        "capo_ec2.types.enable_fast_snapshot_restore_error_set.EnableFastSnapshotRestoreErrorSet"
    ]
    """<p>Information about the snapshots for which fast snapshot restores could not be enabled.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> EnableFastSnapshotRestoresResult:
    out: EnableFastSnapshotRestoresResult = {}  # type: ignore[typeddict-item]
    child_successful = el.find("successful")
    if child_successful is not None:
        import capo_ec2.types.enable_fast_snapshot_restore_success_set

        out["successful"] = (
            capo_ec2.types.enable_fast_snapshot_restore_success_set._deserialize_ec2_query(
                child_successful
            )
        )
    child_unsuccessful = el.find("unsuccessful")
    if child_unsuccessful is not None:
        import capo_ec2.types.enable_fast_snapshot_restore_error_set

        out["unsuccessful"] = (
            capo_ec2.types.enable_fast_snapshot_restore_error_set._deserialize_ec2_query(
                child_unsuccessful
            )
        )
    return out
