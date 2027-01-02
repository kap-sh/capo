"""Generated from Smithy shape ``com.amazonaws.assurance#StartAssessmentReportExportInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_report_control_id_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class StartAssessmentReportExportInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of the environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project the request is scoped to.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the framework to report on.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the framework.</p>"""
    control_ids: NotRequired[
        "capo_assurance.types.assessment_report_control_id_list.AssessmentReportControlIdList"
    ]
    """<p>The control to include in the report. To report on the whole framework, omit this parameter.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StartAssessmentReportExportInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    if "control_ids" in value:
        import capo_assurance.types.assessment_report_control_id_list

        out["controlIds"] = (
            capo_assurance.types.assessment_report_control_id_list._serialize_cbor(
                value["control_ids"]
            )
        )
    return out
