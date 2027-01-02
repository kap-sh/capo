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
def _serialize_cbor(value: ControlReference) -> dict:
    out: dict = {}
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    return out
