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
def serialize_aws_json_1_1(value: Snapshot) -> dict:
    out: dict = {}
    if "snapshot_time" in value:
        import capo_workspaces.types.timestamp

        out["SnapshotTime"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
            value["snapshot_time"]
        )
    if "expiration_time" in value:
        import capo_workspaces.types.timestamp

        out["ExpirationTime"] = capo_workspaces.types.timestamp.serialize_aws_json_1_1(
            value["expiration_time"]
        )
    if "snapshot_properties" in value:
        import capo_workspaces.types.snapshot_properties

        out["SnapshotProperties"] = (
            capo_workspaces.types.snapshot_properties.serialize_aws_json_1_1(
                value["snapshot_properties"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> Snapshot:
    out: Snapshot = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotTime") is not None:
        import capo_workspaces.types.timestamp

        out["snapshot_time"] = capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
            data["SnapshotTime"]
        )
    if data.get("ExpirationTime") is not None:
        import capo_workspaces.types.timestamp

        out["expiration_time"] = (
            capo_workspaces.types.timestamp.deserialize_aws_json_1_1(
                data["ExpirationTime"]
            )
        )
    if data.get("SnapshotProperties") is not None:
        import capo_workspaces.types.snapshot_properties

        out["snapshot_properties"] = (
            capo_workspaces.types.snapshot_properties.deserialize_aws_json_1_1(
                data["SnapshotProperties"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Snapshot) -> dict:
    out: dict = {}
    if "snapshot_time" in value:
        import capo_workspaces.types.timestamp

        out["SnapshotTime"] = capo_workspaces.types.timestamp.serialize_cbor(
            value["snapshot_time"]
        )
    if "expiration_time" in value:
        import capo_workspaces.types.timestamp

        out["ExpirationTime"] = capo_workspaces.types.timestamp.serialize_cbor(
            value["expiration_time"]
        )
    if "snapshot_properties" in value:
        import capo_workspaces.types.snapshot_properties

        out["SnapshotProperties"] = (
            capo_workspaces.types.snapshot_properties.serialize_cbor(
                value["snapshot_properties"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> Snapshot:
    out: Snapshot = {}  # type: ignore[typeddict-item]
    if data.get("SnapshotTime") is not None:
        import capo_workspaces.types.timestamp

        out["snapshot_time"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["SnapshotTime"]
        )
    if data.get("ExpirationTime") is not None:
        import capo_workspaces.types.timestamp

        out["expiration_time"] = capo_workspaces.types.timestamp.deserialize_cbor(
            data["ExpirationTime"]
        )
    if data.get("SnapshotProperties") is not None:
        import capo_workspaces.types.snapshot_properties

        out["snapshot_properties"] = (
            capo_workspaces.types.snapshot_properties.deserialize_cbor(
                data["SnapshotProperties"]
            )
        )
    return out
