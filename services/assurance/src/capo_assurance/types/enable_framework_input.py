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
def serialize_cbor(value: EnableFrameworkInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["project"] = value["project"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    if "assessment_mode" in value:
        import capo_assurance.types.assessment_mode

        out["assessmentMode"] = capo_assurance.types.assessment_mode.serialize_cbor(
            value["assessment_mode"]
        )
    return out


def deserialize_cbor(data: dict) -> EnableFrameworkInput:
    out: EnableFrameworkInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("assessmentMode") is not None:
        import capo_assurance.types.assessment_mode

        out["assessment_mode"] = capo_assurance.types.assessment_mode.deserialize_cbor(
            data["assessmentMode"]
        )
    return out
