"""Generated from Smithy shape ``com.amazonaws.s3tables#ReplicationMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_s3tables.types.replication_metrics_status


class ReplicationMetrics(TypedDict, closed=True):
    status: "capo_s3tables.types.replication_metrics_status.ReplicationMetricsStatus"
    """<p>The status of the replication metrics configuration. Valid values:</p> <ul> <li> <p> <code>enabled</code> – S3 Tables publishes replication metrics for the destination.</p> </li> <li> <p> <code>disabled</code> – S3 Tables doesn't publish replication metrics for the destination.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ReplicationMetrics) -> dict:
    out: dict = {}
    import capo_s3tables.types.replication_metrics_status

    out["status"] = capo_s3tables.types.replication_metrics_status._serialize_json(
        value["status"]
    )
    return out


def _deserialize_json(data: dict) -> ReplicationMetrics:
    out: ReplicationMetrics = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_s3tables.types.replication_metrics_status

        out["status"] = (
            capo_s3tables.types.replication_metrics_status._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_s3tables.types.replication_metrics_status.ReplicationMetricsStatus",
            "",
        )
    return out
