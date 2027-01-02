"""Generated from Smithy shape ``com.amazonaws.resiliencehub#DescribeMetricsExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_resiliencehub.types.metrics_export_status_type
    import capo_resiliencehub.types.s3_location
    import capo_resiliencehub.types.string255
    import capo_resiliencehub.types.string500


class DescribeMetricsExportResponse(TypedDict, closed=True):
    metrics_export_id: "capo_resiliencehub.types.string255.String255"
    """<p>Identifier for the metrics export task.</p>"""
    status: (
        "capo_resiliencehub.types.metrics_export_status_type.MetricsExportStatusType"
    )
    """<p>Indicates the status of the metrics export task.</p>"""
    export_location: NotRequired["capo_resiliencehub.types.s3_location.S3Location"]
    """<p>Specifies the name of the Amazon S3 bucket where the exported metrics is stored.</p>"""
    error_message: NotRequired["capo_resiliencehub.types.string500.String500"]
    """<p>Explains the error that occurred while exporting the metrics.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeMetricsExportResponse:
    out: DescribeMetricsExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("metricsExportId") is not None:
        out["metrics_export_id"] = data["metricsExportId"]
    else:
        out["metrics_export_id"] = ""
    if data.get("status") is not None:
        import capo_resiliencehub.types.metrics_export_status_type

        out["status"] = (
            capo_resiliencehub.types.metrics_export_status_type._deserialize_json(
                data["status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_resiliencehub.types.metrics_export_status_type.MetricsExportStatusType",
            "",
        )
    if data.get("exportLocation") is not None:
        import capo_resiliencehub.types.s3_location

        out["export_location"] = capo_resiliencehub.types.s3_location._deserialize_json(
            data["exportLocation"]
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
