"""Generated from Smithy shape ``com.amazonaws.firehose#ProcessorParameterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_firehose.types.processor_parameter

ProcessorParameterList: TypeAlias = list[
    "capo_firehose.types.processor_parameter.ProcessorParameter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ProcessorParameterList) -> list:
    import capo_firehose.types.processor_parameter

    out: list = []
    for item in value:
        out.append(
            capo_firehose.types.processor_parameter._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ProcessorParameterList:
    import capo_firehose.types.processor_parameter

    out: ProcessorParameterList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_firehose.types.processor_parameter._deserialize_aws_json_1_1(item)
        )
    return out
