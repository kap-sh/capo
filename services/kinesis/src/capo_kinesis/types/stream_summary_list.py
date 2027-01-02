"""Generated from Smithy shape ``com.amazonaws.kinesis#StreamSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kinesis.types.stream_summary

StreamSummaryList: TypeAlias = list["capo_kinesis.types.stream_summary.StreamSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> StreamSummaryList:
    import capo_kinesis.types.stream_summary

    out: StreamSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kinesis.types.stream_summary._deserialize_aws_json_1_1(item))
    return out
