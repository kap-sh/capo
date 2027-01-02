"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DbParameterGroupSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_parameter_group_summary

DbParameterGroupSummaryList: TypeAlias = list[
    "capo_timestream_influxdb.types.db_parameter_group_summary.DbParameterGroupSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbParameterGroupSummaryList:
    import capo_timestream_influxdb.types.db_parameter_group_summary

    out: DbParameterGroupSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_influxdb.types.db_parameter_group_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
