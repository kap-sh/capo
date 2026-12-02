"""Generated from Smithy shape ``com.amazonaws.assurance#ControlSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_description
    import capo_assurance.types.control_id
    import capo_assurance.types.control_title
    import capo_assurance.types.control_type
    import capo_assurance.types.release_status
    import capo_assurance.types.workflow_type


class ControlSummary(TypedDict, closed=True):
    type: "capo_assurance.types.control_type.ControlType"
    """<p>The type of the control.</p>"""
    control_id: NotRequired["capo_assurance.types.control_id.ControlID"]
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    title: NotRequired["capo_assurance.types.control_title.ControlTitle"]
    """<p>The human-readable title of the control.</p>"""
    description: NotRequired[
        "capo_assurance.types.control_description.ControlDescription"
    ]
    """<p>A description of the control.</p>"""
    workflow_type: NotRequired["capo_assurance.types.workflow_type.WorkflowType"]
    """<p>How AWS Assurance evaluates the control. Applies only to leaf controls. Valid values:</p> <ul> <li> <p> <code>automated-scan</code> – Evaluates the configuration of your AWS resources.</p> </li> <li> <p> <code>document</code> – Evaluates the evidence documents that you provide.</p> </li> <li> <p> <code>hybrid</code> – Evaluates both resource configuration and evidence documents.</p> </li> </ul>"""
    status: NotRequired["capo_assurance.types.release_status.ReleaseStatus"]
    """<p>The lifecycle status of the control.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlSummary) -> dict:
    out: dict = {}
    import capo_assurance.types.control_type

    out["type"] = capo_assurance.types.control_type.serialize_cbor(value["type"])
    if "control_id" in value:
        out["controlId"] = value["control_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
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
    return out


def deserialize_cbor(data: dict) -> ControlSummary:
    out: ControlSummary = {}  # type: ignore[typeddict-item]
    if data.get("type") is not None:
        import capo_assurance.types.control_type

        out["type"] = capo_assurance.types.control_type.deserialize_cbor(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_assurance.types.control_type.ControlType", "")
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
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
    return out
