"""Generated from Smithy shape ``com.amazonaws.glue#RetentionMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iceberg_retention_metrics


class RetentionMetrics(TypedDict, closed=True):
    iceberg_metrics: NotRequired[
        "capo_glue.types.iceberg_retention_metrics.IcebergRetentionMetrics"
    ]
    """<p>A structure containing the Iceberg retention metrics for the optimizer run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RetentionMetrics:
    out: RetentionMetrics = {}  # type: ignore[typeddict-item]
    if data.get("IcebergMetrics") is not None:
        import capo_glue.types.iceberg_retention_metrics

        out["iceberg_metrics"] = (
            capo_glue.types.iceberg_retention_metrics._deserialize_aws_json_1_1(
                data["IcebergMetrics"]
            )
        )
    return out
