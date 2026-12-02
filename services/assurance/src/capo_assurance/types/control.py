"""Generated from Smithy shape ``com.amazonaws.assurance#Control``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.control_description
    import capo_assurance.types.control_id
    import capo_assurance.types.control_intent_list
    import capo_assurance.types.control_title
    import capo_assurance.types.control_type
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.release_status
    import capo_assurance.types.requirement_list
    import capo_assurance.types.workflow_type


class Control(TypedDict, closed=True):
    type: "capo_assurance.types.control_type.ControlType"
    """<p>The type of the control.</p>"""
    framework: NotRequired["capo_assurance.types.framework_name.FrameworkName"]
    """<p>The name of the compliance framework.</p>"""
    control_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    framework_version: NotRequired[
        "capo_assurance.types.framework_version.FrameworkVersion"
    ]
    """<p>The version of the compliance framework.</p>"""
    group_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>The parent group ID (for example, "A.2" for control "A.2.2").</p>"""
    title: NotRequired["capo_assurance.types.control_title.ControlTitle"]
    """<p>The human-readable title of the control.</p>"""
    description: NotRequired[
        "capo_assurance.types.control_description.ControlDescription"
    ]
    """<p>A description of the control.</p>"""
    requirements: NotRequired["capo_assurance.types.requirement_list.RequirementList"]
    """<p>The individual checks an assessment scores for this control. Absent when the control has none.</p>"""
    control_intents: NotRequired[
        "capo_assurance.types.control_intent_list.ControlIntentList"
    ]
    """<p>The technical control intents classify how an assessment evaluates this leaf control. Leaf controls only.</p>"""
    workflow_type: NotRequired["capo_assurance.types.workflow_type.WorkflowType"]
    """<p>How AWS Assurance evaluates the control. Applies only to leaf controls. Valid values:</p> <ul> <li> <p> <code>automated-scan</code> – Evaluates the configuration of your AWS resources.</p> </li> <li> <p> <code>document</code> – Evaluates the evidence documents that you provide.</p> </li> <li> <p> <code>hybrid</code> – Evaluates both resource configuration and evidence documents.</p> </li> </ul>"""
    status: NotRequired["capo_assurance.types.release_status.ReleaseStatus"]
    """<p>The lifecycle status of the control.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The time when you created the control. The response includes it only for controls in custom frameworks.</p>"""
    updated_at: NotRequired["datetime.datetime"]
    """<p>The time when the control was last modified. Returned for controls in custom frameworks only.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: Control) -> dict:
    out: dict = {}
    import capo_assurance.types.control_type

    out["type"] = capo_assurance.types.control_type.serialize_cbor(value["type"])
    if "framework" in value:
        out["framework"] = value["framework"]
    if "control_id" in value:
        out["controlId"] = value["control_id"]
    if "framework_version" in value:
        out["frameworkVersion"] = value["framework_version"]
    if "group_id" in value:
        out["groupId"] = value["group_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "requirements" in value:
        import capo_assurance.types.requirement_list

        out["requirements"] = capo_assurance.types.requirement_list.serialize_cbor(
            value["requirements"]
        )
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
    if "status" in value:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.serialize_cbor(
            value["status"]
        )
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


def deserialize_cbor(data: dict) -> Control:
    out: Control = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.control_type

        out["type"] = capo_assurance.types.control_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_assurance.types.control_type.ControlType", "")
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("requirements") is not None:
        import capo_assurance.types.requirement_list

        out["requirements"] = capo_assurance.types.requirement_list.deserialize_cbor(
            data["requirements"]
        )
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
    if data.get("status") is not None:
        import capo_assurance.types.release_status

        out["status"] = capo_assurance.types.release_status.deserialize_cbor(
            data["status"]
        )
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
