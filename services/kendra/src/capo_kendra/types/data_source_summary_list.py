"""Generated from Smithy shape ``com.amazonaws.kendra#DataSourceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.data_source_summary

DataSourceSummaryList: TypeAlias = list[
    "capo_kendra.types.data_source_summary.DataSourceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DataSourceSummaryList:
    import capo_kendra.types.data_source_summary

    out: DataSourceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.data_source_summary._deserialize_aws_json_1_1(item)
        )
    return out
