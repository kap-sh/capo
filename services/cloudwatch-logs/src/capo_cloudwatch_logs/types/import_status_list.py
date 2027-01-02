"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ImportStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.import_status

ImportStatusList: TypeAlias = list[
    "capo_cloudwatch_logs.types.import_status.ImportStatus"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportStatusList) -> list:
    import capo_cloudwatch_logs.types.import_status

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.import_status._serialize_aws_json_1_1(item)
        )
    return out
