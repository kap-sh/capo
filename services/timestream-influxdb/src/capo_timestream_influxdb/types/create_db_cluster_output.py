"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#CreateDbClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.cluster_status
    import capo_timestream_influxdb.types.db_cluster_id


class CreateDbClusterOutput(TypedDict, closed=True):
    db_cluster_id: NotRequired[
        "capo_timestream_influxdb.types.db_cluster_id.DbClusterId"
    ]
    """<p>A service-generated unique identifier.</p>"""
    db_cluster_status: NotRequired[
        "capo_timestream_influxdb.types.cluster_status.ClusterStatus"
    ]
    """<p>The status of the DB cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateDbClusterOutput:
    out: CreateDbClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("dbClusterId") is not None:
        out["db_cluster_id"] = data["dbClusterId"]
    if data.get("dbClusterStatus") is not None:
        import capo_timestream_influxdb.types.cluster_status

        out["db_cluster_status"] = (
            capo_timestream_influxdb.types.cluster_status._deserialize_aws_json_1_0(
                data["dbClusterStatus"]
            )
        )
    return out
