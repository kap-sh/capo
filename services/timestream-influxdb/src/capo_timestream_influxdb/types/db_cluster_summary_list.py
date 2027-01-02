"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DbClusterSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_cluster_summary

DbClusterSummaryList: TypeAlias = list[
    "capo_timestream_influxdb.types.db_cluster_summary.DbClusterSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> DbClusterSummaryList:
    import capo_timestream_influxdb.types.db_cluster_summary

    out: DbClusterSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_influxdb.types.db_cluster_summary._deserialize_aws_json_1_0(
                item
            )
        )
    return out
