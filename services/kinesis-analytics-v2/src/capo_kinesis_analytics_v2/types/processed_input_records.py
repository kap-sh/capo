"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ProcessedInputRecords``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.processed_input_record

ProcessedInputRecords: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.processed_input_record.ProcessedInputRecord"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ProcessedInputRecords:
    return [item for item in data if item is not None]
