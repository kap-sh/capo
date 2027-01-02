"""Generated from Smithy shape ``com.amazonaws.ec2#DisableFastSnapshotRestoreStateErrorSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.disable_fast_snapshot_restore_state_error_item

DisableFastSnapshotRestoreStateErrorSet: TypeAlias = list[
    "capo_ec2.types.disable_fast_snapshot_restore_state_error_item.DisableFastSnapshotRestoreStateErrorItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DisableFastSnapshotRestoreStateErrorSet:
    import capo_ec2.types.disable_fast_snapshot_restore_state_error_item

    out: DisableFastSnapshotRestoreStateErrorSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.disable_fast_snapshot_restore_state_error_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> DisableFastSnapshotRestoreStateErrorSet:
    import capo_ec2.types.disable_fast_snapshot_restore_state_error_item

    out: DisableFastSnapshotRestoreStateErrorSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.disable_fast_snapshot_restore_state_error_item._deserialize_ec2_query(
                child
            )
        )
    return out
