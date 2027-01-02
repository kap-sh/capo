"""Generated from Smithy shape ``com.amazonaws.kinesis#QueueStreamFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.queue_stream_filter

QueueStreamFilterList: TypeAlias = list[
    "capo_kinesis.types.queue_stream_filter.QueueStreamFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: QueueStreamFilterList) -> list:
    import capo_kinesis.types.queue_stream_filter

    out: list = []
    for item in value:
        out.append(capo_kinesis.types.queue_stream_filter._serialize_aws_json_1_1(item))
    return out
