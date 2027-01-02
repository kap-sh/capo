"""Generated from Smithy shape ``com.amazonaws.lightsail#InstanceSnapshotList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.instance_snapshot

InstanceSnapshotList: TypeAlias = list[
    "capo_lightsail.types.instance_snapshot.InstanceSnapshot"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceSnapshotList:
    import capo_lightsail.types.instance_snapshot

    out: InstanceSnapshotList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.instance_snapshot._deserialize_aws_json_1_1(item)
        )
    return out
