"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DbInstanceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_instance_summary

DbInstanceSummaryList: TypeAlias = list[
    "capo_timestream_influxdb.types.db_instance_summary.DbInstanceSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbInstanceSummaryList:
    import capo_timestream_influxdb.types.db_instance_summary

    out: DbInstanceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_influxdb.types.db_instance_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
