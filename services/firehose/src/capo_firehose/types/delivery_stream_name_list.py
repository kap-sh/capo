"""Generated from Smithy shape ``com.amazonaws.firehose#DeliveryStreamNameList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.delivery_stream_name

DeliveryStreamNameList: TypeAlias = list[
    "capo_firehose.types.delivery_stream_name.DeliveryStreamName"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DeliveryStreamNameList:
    return [item for item in data if item is not None]
