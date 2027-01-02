"""Generated from Smithy shape ``com.amazonaws.lightsail#DiskSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.disk_snapshot

DiskSnapshotList: TypeAlias = list["capo_lightsail.types.disk_snapshot.DiskSnapshot"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DiskSnapshotList:
    import capo_lightsail.types.disk_snapshot

    out: DiskSnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.disk_snapshot._deserialize_aws_json_1_1(item))
    return out
