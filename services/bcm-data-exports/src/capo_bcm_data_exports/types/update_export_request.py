"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#UpdateExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.arn
    import capo_bcm_data_exports.types.export


class UpdateExportRequest(TypedDict, closed=True):
    export_arn: "capo_bcm_data_exports.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) for this export.</p>"""
    export: "capo_bcm_data_exports.types.export.Export"
    """<p>The name and query details for the export.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateExportRequest) -> dict:
    out: dict = {}
    out["ExportArn"] = value["export_arn"]
    import capo_bcm_data_exports.types.export

    out["Export"] = capo_bcm_data_exports.types.export._serialize_aws_json_1_1(
        value["export"]
    )
    return out
