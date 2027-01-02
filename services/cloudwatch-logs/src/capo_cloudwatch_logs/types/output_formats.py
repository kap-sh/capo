"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#OutputFormats``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.output_format

OutputFormats: TypeAlias = list["capo_cloudwatch_logs.types.output_format.OutputFormat"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OutputFormats:
    import capo_cloudwatch_logs.types.output_format

    out: OutputFormats = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cloudwatch_logs.types.output_format._deserialize_aws_json_1_1(item)
        )
    return out
