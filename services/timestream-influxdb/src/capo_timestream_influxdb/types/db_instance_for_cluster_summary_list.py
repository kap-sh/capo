"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DbInstanceForClusterSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_instance_for_cluster_summary

DbInstanceForClusterSummaryList: TypeAlias = list[
    "capo_timestream_influxdb.types.db_instance_for_cluster_summary.DbInstanceForClusterSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbInstanceForClusterSummaryList:
    import capo_timestream_influxdb.types.db_instance_for_cluster_summary

    out: DbInstanceForClusterSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_influxdb.types.db_instance_for_cluster_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
