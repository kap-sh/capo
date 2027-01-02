"""Generated from Smithy shape ``com.amazonaws.workspaces#SnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.snapshot

SnapshotList: TypeAlias = list["capo_workspaces.types.snapshot.Snapshot"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapshotList:
    import capo_workspaces.types.snapshot

    out: SnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.snapshot._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SnapshotList:
    import capo_workspaces.types.snapshot

    out: SnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_workspaces.types.snapshot._deserialize_cbor(item))
    return out
