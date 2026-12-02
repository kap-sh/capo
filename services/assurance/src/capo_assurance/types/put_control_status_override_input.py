"""Generated from Smithy shape ``com.amazonaws.assurance#PutControlStatusOverrideInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.justification
    import capo_assurance.types.project_name
    import capo_assurance.types.requirement_id
    import capo_assurance.types.status_override_type


class PutControlStatusOverrideInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of this governance environment.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The identifier of the control. The control must exist in the framework version.</p>"""
    requirement_id: NotRequired["capo_assurance.types.requirement_id.RequirementId"]
    """<p>The identifier of a requirement of the control. Specify it to declare or remove a decision on that requirement only. Omit it to apply the decision to the whole control. If the requirement doesn't belong to the control, AWS Assurance returns a <code>ValidationException</code>.</p>"""
    type: "capo_assurance.types.status_override_type.StatusOverrideType"
    """<p>The decision to declare. Specify one of the following values:</p> <ul> <li> <p> <code>NOT_APPLICABLE</code> – Excludes the control or requirement from the project's outcome. Requires a <code>justification</code>. If a decision already exists, the new justification replaces it, and AWS Assurance updates <code>declaredBy</code> and <code>declaredAt</code>.</p> </li> <li> <p> <code>NONE</code> – Removes the current decision on the specified control or requirement. If you remove the decision on a control, the decisions on its individual requirements stay in place. A requirement stays not applicable while its control is not applicable.</p> </li> </ul>"""
    justification: NotRequired["capo_assurance.types.justification.Justification"]
    """<p>The reason that the control or requirement doesn't apply to the project. AWS Assurance keeps it as evidence for the decision. Required when <code>type</code> is <code>NOT_APPLICABLE</code>, and must contain 1–1,024 characters that aren't all whitespace. Omit it when <code>type</code> is <code>NONE</code>.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutControlStatusOverrideInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["project"] = value["project"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "requirement_id" in value:
        out["requirementId"] = value["requirement_id"]
    import capo_assurance.types.status_override_type

    out["type"] = capo_assurance.types.status_override_type.serialize_cbor(
        value["type"]
    )
    if "justification" in value:
        out["justification"] = value["justification"]
    return out


def deserialize_cbor(data: dict) -> PutControlStatusOverrideInput:
    out: PutControlStatusOverrideInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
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
    if data.get("requirementId") is not None:
        out["requirement_id"] = data["requirementId"]
    if data.get("type") is not None:
        import capo_assurance.types.status_override_type

        out["type"] = capo_assurance.types.status_override_type.deserialize_cbor(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_assurance.types.status_override_type.StatusOverrideType", ""
        )
    if data.get("justification") is not None:
        out["justification"] = data["justification"]
    return out


def redact_sensitive(value: PutControlStatusOverrideInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "justification" in value:
        out["justification"] = "*** Sensitive Data Redacted ***"
    return out
