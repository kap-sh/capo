"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#RecordColumns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.record_column

RecordColumns: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.record_column.RecordColumn"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecordColumns) -> list:
    import capo_kinesis_analytics_v2.types.record_column

    out: list = []
    for item in value:
        out.append(
            capo_kinesis_analytics_v2.types.record_column._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RecordColumns:
    import capo_kinesis_analytics_v2.types.record_column

    out: RecordColumns = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kinesis_analytics_v2.types.record_column._deserialize_aws_json_1_1(
                item
            )
        )
    return out
