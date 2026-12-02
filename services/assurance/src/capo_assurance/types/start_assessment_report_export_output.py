"""Generated from Smithy shape ``com.amazonaws.assurance#StartAssessmentReportExportOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.export_id


class StartAssessmentReportExportOutput(TypedDict, closed=True):
    export_id: "capo_assurance.types.export_id.ExportId"
    """<p>The identifier of the export. Use it to check the export status and to get the report.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartAssessmentReportExportOutput) -> dict:
    out: dict = {}
    out["exportId"] = value["export_id"]
    return out


def deserialize_cbor(data: dict) -> StartAssessmentReportExportOutput:
    out: StartAssessmentReportExportOutput = {}  # type: ignore[typeddict-item]
    if data.get("exportId") is not None:
        out["export_id"] = data["exportId"]
    else:
        out["export_id"] = ""
    return out
