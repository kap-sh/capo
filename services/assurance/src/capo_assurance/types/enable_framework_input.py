"""Generated from Smithy shape ``com.amazonaws.assurance#EnableFrameworkInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_mode
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class EnableFrameworkInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The version of the compliance framework.</p>"""
    assessment_mode: NotRequired["capo_assurance.types.assessment_mode.AssessmentMode"]
    """<p>The way that assessments run for the framework. The default is <code>SCHEDULED</code>.</p> <ul> <li> <p> <code>CONTINUOUS</code> – Runs assessments when a relevant change occurs.</p> </li> <li> <p> <code>SCHEDULED</code> – Runs assessments on a recurring schedule.</p> </li> </ul>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: EnableFrameworkInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["project"] = value["project"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    if "assessment_mode" in value:
        import capo_assurance.types.assessment_mode

        out["assessmentMode"] = capo_assurance.types.assessment_mode._serialize_cbor(
            value["assessment_mode"]
        )
    return out
