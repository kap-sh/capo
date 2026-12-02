"""Generated from Smithy shape ``com.amazonaws.assurance#EnabledFrameworkSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.assessment_mode
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_type
    import capo_assurance.types.framework_version
    import capo_assurance.types.project_name


class EnabledFrameworkSummary(TypedDict, closed=True):
    framework: NotRequired["capo_assurance.types.framework_name.FrameworkName"]
    """<p>The name of the compliance framework.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The version of the compliance framework.</p>"""
    assessment_mode: NotRequired["capo_assurance.types.assessment_mode.AssessmentMode"]
    """<p>The way that assessments run for the framework. This field is empty if assessment modes aren't available for your account.</p>"""
    project: NotRequired["capo_assurance.types.project_name.ProjectName"]
    """<p>The name of the project.</p>"""
    type: NotRequired["capo_assurance.types.framework_type.FrameworkType"]
    """<p>The type of the compliance framework.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the framework was enabled.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the enablement was last updated.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: EnabledFrameworkSummary) -> dict:
    out: dict = {}
    if "framework" in value:
        out["framework"] = value["framework"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    if "assessment_mode" in value:
        import capo_assurance.types.assessment_mode

        out["assessmentMode"] = capo_assurance.types.assessment_mode.serialize_cbor(
            value["assessment_mode"]
        )
    if "project" in value:
        out["project"] = value["project"]
    if "type" in value:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.serialize_cbor(value["type"])
    if "created_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["createdAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["created_at"]
        )
    if "updated_at" in value:
        import capo_assurance.types._prelude.timestamp

        out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
            value["updated_at"]
        )
    return out


def deserialize_cbor(data: dict) -> EnabledFrameworkSummary:
    out: EnabledFrameworkSummary = {}  # type: ignore[typeddict-item]
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("assessmentMode") is not None:
        import capo_assurance.types.assessment_mode

        out["assessment_mode"] = capo_assurance.types.assessment_mode.deserialize_cbor(
            data["assessmentMode"]
        )
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("type") is not None:
        import capo_assurance.types.framework_type

        out["type"] = capo_assurance.types.framework_type.deserialize_cbor(data["type"])
    if data.get("createdAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["created_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    return out
