"""Generated from Smithy shape ``com.amazonaws.assurance#AnnotationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_id
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class AnnotationSummary(TypedDict, closed=True):
    environment: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The name of the governance environment the annotation belongs to.</p>"""
    evidence_id: "str"
    """<p>The identifier of the evidence the annotation applies to.</p>"""
    evidence_version: "int"
    """<p>The version number of the evidence the annotation applies to.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    assessment_id: "capo_assurance.types.assessment_id.AssessmentId"
    """<p>The identifier of the assessment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AnnotationSummary) -> dict:
    out: dict = {}
    out["environment"] = value["environment"]
    out["evidenceId"] = value["evidence_id"]
    out["evidenceVersion"] = value["evidence_version"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["assessmentId"] = value["assessment_id"]
    return out


def deserialize_cbor(data: dict) -> AnnotationSummary:
    out: AnnotationSummary = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("evidenceVersion") is not None:
        out["evidence_version"] = data["evidenceVersion"]
    else:
        out["evidence_version"] = 0
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("assessmentId") is not None:
        out["assessment_id"] = data["assessmentId"]
    else:
        out["assessment_id"] = ""
    return out
