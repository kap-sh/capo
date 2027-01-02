"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#SnapshotSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.snapshot_details

SnapshotSummaries: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.snapshot_details.SnapshotDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SnapshotSummaries:
    import capo_kinesis_analytics_v2.types.snapshot_details

    out: SnapshotSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.snapshot_details._deserialize_aws_json_1_1(
                item
            )
        )
    return out
