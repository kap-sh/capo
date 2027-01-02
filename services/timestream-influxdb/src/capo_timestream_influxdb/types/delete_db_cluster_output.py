"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DeleteDbClusterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.cluster_status


class DeleteDbClusterOutput(TypedDict, closed=True):
    db_cluster_status: NotRequired[
        "capo_timestream_influxdb.types.cluster_status.ClusterStatus"
    ]
    """<p>The status of the DB cluster.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteDbClusterOutput:
    out: DeleteDbClusterOutput = {}  # type: ignore[typeddict-item]
    if data.get("dbClusterStatus") is not None:
        import capo_timestream_influxdb.types.cluster_status

        out["db_cluster_status"] = (
            capo_timestream_influxdb.types.cluster_status._deserialize_aws_json_1_0(
                data["dbClusterStatus"]
            )
        )
    return out
