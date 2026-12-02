"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateControlInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_description
    import capo_assurance.types.control_id
    import capo_assurance.types.control_intent_list
    import capo_assurance.types.control_title
    import capo_assurance.types.display_order
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.requirement_list
    import capo_assurance.types.workflow_type


class UpdateControlInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    parent_control_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>The identifier of the parent control group.</p>"""
    title: NotRequired["capo_assurance.types.control_title.ControlTitle"]
    """<p>The new display name for the control. Omit to leave it unchanged.</p>"""
    description: NotRequired[
        "capo_assurance.types.control_description.ControlDescription"
    ]
    """<p>The new description for the control. Omit to leave it unchanged.</p>"""
    requirements: NotRequired["capo_assurance.types.requirement_list.RequirementList"]
    """<p>The replacement set of requirements. Supplying this replaces the control's existing requirements in full; omit to leave them unchanged.</p>"""
    display_order: NotRequired["capo_assurance.types.display_order.DisplayOrder"]
    """<p>The ordering key that determines the display sequence within the framework.</p>"""
    control_intents: NotRequired[
        "capo_assurance.types.control_intent_list.ControlIntentList"
    ]
    """<p>The technical control intents that classify how an assessment evaluates this leaf control. Supplying at least one intent makes the control eligible for automated scanning. Leaf controls only.</p>"""
    workflow_type: NotRequired["capo_assurance.types.workflow_type.WorkflowType"]
    """<p>The optional evaluation workflow type. When omitted and controlIntents are present, the service defaults this to automated-scan. Leaf controls only.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateControlInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "parent_control_id" in value:
        out["parentControlId"] = value["parent_control_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "requirements" in value:
        import capo_assurance.types.requirement_list

        out["requirements"] = capo_assurance.types.requirement_list.serialize_cbor(
            value["requirements"]
        )
    if "display_order" in value:
        out["displayOrder"] = value["display_order"]
    if "control_intents" in value:
        import capo_assurance.types.control_intent_list

        out["controlIntents"] = capo_assurance.types.control_intent_list.serialize_cbor(
            value["control_intents"]
        )
    if "workflow_type" in value:
        import capo_assurance.types.workflow_type

        out["workflowType"] = capo_assurance.types.workflow_type.serialize_cbor(
            value["workflow_type"]
        )
    return out


def deserialize_cbor(data: dict) -> UpdateControlInput:
    out: UpdateControlInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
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
    if data.get("parentControlId") is not None:
        out["parent_control_id"] = data["parentControlId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("requirements") is not None:
        import capo_assurance.types.requirement_list

        out["requirements"] = capo_assurance.types.requirement_list.deserialize_cbor(
            data["requirements"]
        )
    if data.get("displayOrder") is not None:
        out["display_order"] = data["displayOrder"]
    if data.get("controlIntents") is not None:
        import capo_assurance.types.control_intent_list

        out["control_intents"] = (
            capo_assurance.types.control_intent_list.deserialize_cbor(
                data["controlIntents"]
            )
        )
    if data.get("workflowType") is not None:
        import capo_assurance.types.workflow_type

        out["workflow_type"] = capo_assurance.types.workflow_type.deserialize_cbor(
            data["workflowType"]
        )
    return out
