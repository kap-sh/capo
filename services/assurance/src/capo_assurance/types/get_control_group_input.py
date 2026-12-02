"""Generated from Smithy shape ``com.amazonaws.assurance#GetControlGroupInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version


class GetControlGroupInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetControlGroupInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["controlId"] = value["control_id"]
    out["frameworkVersion"] = value["framework_version"]
    return out


def deserialize_cbor(data: dict) -> GetControlGroupInput:
    out: GetControlGroupInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    return out
