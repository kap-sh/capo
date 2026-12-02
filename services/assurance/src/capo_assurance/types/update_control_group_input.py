"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateControlGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_description
    import capo_assurance.types.control_id
    import capo_assurance.types.control_title
    import capo_assurance.types.display_order
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version


class UpdateControlGroupInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    title: NotRequired["capo_assurance.types.control_title.ControlTitle"]
    """<p>The new display name for the control group. Omit to leave it unchanged.</p>"""
    description: NotRequired[
        "capo_assurance.types.control_description.ControlDescription"
    ]
    """<p>The new description for the control group. Omit to leave it unchanged.</p>"""
    display_order: NotRequired["capo_assurance.types.display_order.DisplayOrder"]
    """<p>The ordering key that determines the display sequence within the framework.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateControlGroupInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "title" in value:
        out["title"] = value["title"]
    if "description" in value:
        out["description"] = value["description"]
    if "display_order" in value:
        out["displayOrder"] = value["display_order"]
    return out


def deserialize_cbor(data: dict) -> UpdateControlGroupInput:
    out: UpdateControlGroupInput = {}  # type: ignore[typeddict-item]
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
    if data.get("title") is not None:
        out["title"] = data["title"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("displayOrder") is not None:
        out["display_order"] = data["displayOrder"]
    return out
