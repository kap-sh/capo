"""Generated from Smithy shape ``com.amazonaws.assurance#DisableFrameworkOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.project_name


class DisableFrameworkOutput(TypedDict, closed=True):
    environment: "capo_assurance.types.environment_id.EnvironmentId"
    """<p>The name of the governance environment the framework belongs to.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project that the framework was disabled for.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DisableFrameworkOutput) -> dict:
    out: dict = {}
    out["environment"] = value["environment"]
    out["framework"] = value["framework"]
    out["project"] = value["project"]
    return out


def deserialize_cbor(data: dict) -> DisableFrameworkOutput:
    out: DisableFrameworkOutput = {}  # type: ignore[typeddict-item]
    if data.get("environment") is not None:
        out["environment"] = data["environment"]
    else:
        out["environment"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    return out
