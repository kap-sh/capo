"""Generated from Smithy shape ``com.amazonaws.kinesisanalyticsv2#ParsedInputRecord``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics_v2.types.parsed_input_record_field

ParsedInputRecord: TypeAlias = list[
    "capo_kinesis_analytics_v2.types.parsed_input_record_field.ParsedInputRecordField"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ParsedInputRecord:
    return [item for item in data if item is not None]
