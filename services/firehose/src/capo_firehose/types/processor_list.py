"""Generated from Smithy shape ``com.amazonaws.firehose#ProcessorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.processor

ProcessorList: TypeAlias = list["capo_firehose.types.processor.Processor"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProcessorList) -> list:
    import capo_firehose.types.processor

    out: list = []
    for item in value:
        out.append(capo_firehose.types.processor._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ProcessorList:
    import capo_firehose.types.processor

    out: ProcessorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_firehose.types.processor._deserialize_aws_json_1_1(item))
    return out
