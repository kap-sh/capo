"""Generated from Smithy shape ``com.amazonaws.assurance#ControlReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version


class ControlReference(TypedDict, closed=True):
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The framework identifier.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The framework version.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier within the framework.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ControlReference) -> dict:
    out: dict = {}
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    return out


def deserialize_cbor(data: dict) -> ControlReference:
    out: ControlReference = {}  # type: ignore[typeddict-item]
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
    return out
