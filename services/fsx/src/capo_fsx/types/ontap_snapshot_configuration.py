"""Generated from Smithy shape ``com.amazonaws.fsx#OntapSnapshotConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.expiry_time
    import capo_fsx.types.snaplock_expiry_time
    import capo_fsx.types.snapmirror_label
    import capo_fsx.types.snapshot_size_in_megabytes
    import capo_fsx.types.uuid


class OntapSnapshotConfiguration(TypedDict, closed=True):
    size_in_megabytes: NotRequired[
        "capo_fsx.types.snapshot_size_in_megabytes.SnapshotSizeInMegabytes"
    ]
    """<p>The configured size of the snapshot, in megabytes (MBs).</p>"""
    snapmirror_label: NotRequired["capo_fsx.types.snapmirror_label.SnapmirrorLabel"]
    """<p>The SnapMirror label of the snapshot. SnapMirror policies use labels to select which snapshots to replicate to a destination volume.</p>"""
    expiry_time: NotRequired["capo_fsx.types.expiry_time.ExpiryTime"]
    """<p>The date and time when the snapshot expires. You can't delete the snapshot before this time.</p>"""
    snaplock_expiry_time: NotRequired[
        "capo_fsx.types.snaplock_expiry_time.SnaplockExpiryTime"
    ]
    """<p>The date and time until which the snapshot is locked. This setting takes effect only if snapshot locking is enabled on the volume. Snapshot locking is separate from SnapLock, and enabling SnapLock on a volume doesn't enable snapshot locking. You can't delete the snapshot before this time.</p>"""
    uuid: NotRequired["capo_fsx.types.uuid.UUID"]
    """<p>The snapshot's universally unique identifier (UUID).</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: OntapSnapshotConfiguration) -> dict:
    out: dict = {}
    if "size_in_megabytes" in value:
        out["SizeInMegabytes"] = value["size_in_megabytes"]
    if "snapmirror_label" in value:
        out["SnapmirrorLabel"] = value["snapmirror_label"]
    if "expiry_time" in value:
        import capo_fsx.types.expiry_time

        out["ExpiryTime"] = capo_fsx.types.expiry_time.serialize_aws_json_1_1(
            value["expiry_time"]
        )
    if "snaplock_expiry_time" in value:
        import capo_fsx.types.snaplock_expiry_time

        out["SnaplockExpiryTime"] = (
            capo_fsx.types.snaplock_expiry_time.serialize_aws_json_1_1(
                value["snaplock_expiry_time"]
            )
        )
    if "uuid" in value:
        out["UUID"] = value["uuid"]
    return out


def deserialize_aws_json_1_1(data: dict) -> OntapSnapshotConfiguration:
    out: OntapSnapshotConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("SizeInMegabytes") is not None:
        out["size_in_megabytes"] = data["SizeInMegabytes"]
    if data.get("SnapmirrorLabel") is not None:
        out["snapmirror_label"] = data["SnapmirrorLabel"]
    if data.get("ExpiryTime") is not None:
        import capo_fsx.types.expiry_time

        out["expiry_time"] = capo_fsx.types.expiry_time.deserialize_aws_json_1_1(
            data["ExpiryTime"]
        )
    if data.get("SnaplockExpiryTime") is not None:
        import capo_fsx.types.snaplock_expiry_time

        out["snaplock_expiry_time"] = (
            capo_fsx.types.snaplock_expiry_time.deserialize_aws_json_1_1(
                data["SnaplockExpiryTime"]
            )
        )
    if data.get("UUID") is not None:
        out["uuid"] = data["UUID"]
    return out
