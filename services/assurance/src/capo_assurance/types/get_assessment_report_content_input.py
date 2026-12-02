"""Generated from Smithy shape ``com.amazonaws.assurance#GetAssessmentReportContentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.export_id
    import capo_assurance.types.project_name


class GetAssessmentReportContentInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project the export belongs to.</p>"""
    export_id: "capo_assurance.types.export_id.ExportId"
    """<p>The identifier of an export that has the status <code>COMPLETED</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetAssessmentReportContentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["exportId"] = value["export_id"]
    return out


def deserialize_cbor(data: dict) -> GetAssessmentReportContentInput:
    out: GetAssessmentReportContentInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("exportId") is not None:
        out["export_id"] = data["exportId"]
    else:
        out["export_id"] = ""
    return out
