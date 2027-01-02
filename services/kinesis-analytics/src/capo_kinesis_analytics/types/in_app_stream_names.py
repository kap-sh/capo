"""Generated from Smithy shape ``com.amazonaws.kinesisanalytics#InAppStreamNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis_analytics.types.in_app_stream_name

InAppStreamNames: TypeAlias = list[
    "capo_kinesis_analytics.types.in_app_stream_name.InAppStreamName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InAppStreamNames:
    return [item for item in data if item is not None]
