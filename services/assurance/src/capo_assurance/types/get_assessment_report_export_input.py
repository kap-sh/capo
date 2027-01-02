"""Generated from Smithy shape ``com.amazonaws.assurance#GetAssessmentReportExportInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.export_id
    import capo_assurance.types.project_name


class GetAssessmentReportExportInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project the export belongs to.</p>"""
    export_id: "capo_assurance.types.export_id.ExportId"
    """<p>The identifier of the export.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetAssessmentReportExportInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["exportId"] = value["export_id"]
    return out
