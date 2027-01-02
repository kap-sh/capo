"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#DeleteExportResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.arn


class DeleteExportResponse(TypedDict, closed=True):
    export_arn: NotRequired["capo_bcm_data_exports.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) for this export.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteExportResponse:
    out: DeleteExportResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExportArn") is not None:
        out["export_arn"] = data["ExportArn"]
    return out
