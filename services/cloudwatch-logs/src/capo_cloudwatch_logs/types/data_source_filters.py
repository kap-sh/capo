"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#DataSourceFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.data_source_filter

DataSourceFilters: TypeAlias = list[
    "capo_cloudwatch_logs.types.data_source_filter.DataSourceFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DataSourceFilters) -> list:
    import capo_cloudwatch_logs.types.data_source_filter

    out: list = []
    for item in value:
        out.append(
            capo_cloudwatch_logs.types.data_source_filter._serialize_aws_json_1_1(item)
        )
    return out
