"""Generated from Smithy shape ``com.amazonaws.dynamodb#KinesisDataStreamDestinations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dynamodb.types.kinesis_data_stream_destination

KinesisDataStreamDestinations: TypeAlias = list[
    "capo_dynamodb.types.kinesis_data_stream_destination.KinesisDataStreamDestination"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> KinesisDataStreamDestinations:
    import capo_dynamodb.types.kinesis_data_stream_destination

    out: KinesisDataStreamDestinations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dynamodb.types.kinesis_data_stream_destination._deserialize_aws_json_1_0(
                item
            )
        )
    return out
