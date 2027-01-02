"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#RawInputRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.raw_input_record

RawInputRecords: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.raw_input_record.RawInputRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RawInputRecords:
    return [item for item in data if item is not None]
