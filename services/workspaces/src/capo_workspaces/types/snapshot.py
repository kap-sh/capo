"""Generated from Smithy shape ``com.amazonaws.workspaces#Snapshot``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.snapshot_properties
    import capo_workspaces.types.timestamp


class Snapshot(TypedDict, closed=True):
    snapshot_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The time when the snapshot was created.</p>"""
    expiration_time: NotRequired["capo_workspaces.types.timestamp.Timestamp"]
    """<p>The time when the snapshot expires. After this time, you can't use the snapshot to restore or rebuild the WorkSpace.</p>"""
    snapshot_properties: NotRequired[
        "capo_workspaces.types.snapshot_properties.SnapshotProperties"
    ]
    """<p>The properties of the snapshot, including how it differs from the WorkSpace as it is now.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Snapshot:
    out: Snapshot = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotTime") is not None:
        import capo_workspaces.types.timestamp

        out["snapshot_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["SnapshotTime"]
            )
        )
    if data.get("ExpirationTime") is not None:
        import capo_workspaces.types.timestamp

        out["expiration_time"] = (
            capo_workspaces.types.timestamp._deserialize_aws_json_1_1(
                data["ExpirationTime"]
            )
        )
    if data.get("SnapshotProperties") is not None:
        import capo_workspaces.types.snapshot_properties

        out["snapshot_properties"] = (
            capo_workspaces.types.snapshot_properties._deserialize_aws_json_1_1(
                data["SnapshotProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Snapshot:
    out: Snapshot = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotTime") is not None:
        import capo_workspaces.types.timestamp

        out["snapshot_time"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["SnapshotTime"]
        )
    if data.get("ExpirationTime") is not None:
        import capo_workspaces.types.timestamp

        out["expiration_time"] = capo_workspaces.types.timestamp._deserialize_cbor(
            data["ExpirationTime"]
        )
    if data.get("SnapshotProperties") is not None:
        import capo_workspaces.types.snapshot_properties

        out["snapshot_properties"] = (
            capo_workspaces.types.snapshot_properties._deserialize_cbor(
                data["SnapshotProperties"]
            )
        )
    return out
