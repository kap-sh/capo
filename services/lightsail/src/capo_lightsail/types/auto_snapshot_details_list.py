"""Generated from Smithy shape ``com.amazonaws.lightsail#AutoSnapshotDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.auto_snapshot_details

AutoSnapshotDetailsList: TypeAlias = list[
    "capo_lightsail.types.auto_snapshot_details.AutoSnapshotDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AutoSnapshotDetailsList:
    import capo_lightsail.types.auto_snapshot_details

    out: AutoSnapshotDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lightsail.types.auto_snapshot_details._deserialize_aws_json_1_1(item)
        )
    return out
