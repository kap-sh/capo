"""Generated from Smithy shape ``com.amazonaws.glue#OrphanFileDeletionMetrics``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.iceberg_orphan_file_deletion_metrics


class OrphanFileDeletionMetrics(TypedDict, closed=True):
    iceberg_metrics: NotRequired[
        "capo_glue.types.iceberg_orphan_file_deletion_metrics.IcebergOrphanFileDeletionMetrics"
    ]
    """<p>A structure containing the Iceberg orphan file deletion metrics for the optimizer run.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> OrphanFileDeletionMetrics:
    out: OrphanFileDeletionMetrics = {}  # type: ignore[typeddict-item]
    if data.get("IcebergMetrics") is not None:
        import capo_glue.types.iceberg_orphan_file_deletion_metrics

        out["iceberg_metrics"] = (
            capo_glue.types.iceberg_orphan_file_deletion_metrics._deserialize_aws_json_1_1(
                data["IcebergMetrics"]
            )
        )
    return out
