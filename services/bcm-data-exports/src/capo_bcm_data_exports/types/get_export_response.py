"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#GetExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.export
    import capo_bcm_data_exports.types.export_status


class GetExportResponse(TypedDict, closed=True):
    export: NotRequired["capo_bcm_data_exports.types.export.Export"]
    """<p>The data for this specific export.</p>"""
    export_status: NotRequired["capo_bcm_data_exports.types.export_status.ExportStatus"]
    """<p>The status of this specific export.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetExportResponse:
    out: GetExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("Export") is not None:
        import capo_bcm_data_exports.types.export

        out["export"] = capo_bcm_data_exports.types.export._deserialize_aws_json_1_1(
            data["Export"]
        )
    if data.get("ExportStatus") is not None:
        import capo_bcm_data_exports.types.export_status

        out["export_status"] = (
            capo_bcm_data_exports.types.export_status._deserialize_aws_json_1_1(
                data["ExportStatus"]
            )
        )
    return out
