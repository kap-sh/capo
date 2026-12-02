"""Generated from Smithy shape ``com.amazonaws.assurance#EnableFrameworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.assessment_mode
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_type
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class EnableFrameworkOutput(TypedDict, closed=True):
    environment: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The name of the governance environment the framework belongs to.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The version of the compliance framework.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    type: "capo_assurance.types.framework_type.FrameworkType"
    """<p>The type of the compliance framework.</p>"""
    assessment_mode: NotRequired["capo_assurance.types.assessment_mode.AssessmentMode"]
    """<p>The way that assessments run for the framework. This field is empty if assessment modes aren't available for your account.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnableFrameworkOutput) -> dict:
    out: dict = {}
    out["environment"] = value["environment"]
    out["framework"] = value["framework"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    out["project"] = value["project"]
    import capo_assurance.types.framework_type

    out["type"] = capo_assurance.types.framework_type.serialize_cbor(value["type"])
    if "assessment_mode" in value:
        import capo_assurance.types.assessment_mode

        out["assessmentMode"] = capo_assurance.types.assessment_mode.serialize_cbor(
            value["assessment_mode"]
        )
    return out


def deserialize_cbor(data: dict) -> EnableFrameworkOutput:
    out: EnableFrameworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("type") is not None:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast(
            "capo_assurance.types.framework_type.FrameworkType", ""
        )
    if data.get("assessmentMode") is not None:
        import capo_assurance.types.assessment_mode

        out["assessment_mode"] = capo_assurance.types.assessment_mode.deserialize_cbor(
            data["assessmentMode"]
        )
    return out
