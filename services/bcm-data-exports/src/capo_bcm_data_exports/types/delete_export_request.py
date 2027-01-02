"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#DeleteExportRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.arn


class DeleteExportRequest(TypedDict, closed=True):
    export_arn: "capo_bcm_data_exports.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) for this export.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteExportRequest) -> dict:
    out: dict = {}
    out["ExportArn"] = value["export_arn"]
    return out
