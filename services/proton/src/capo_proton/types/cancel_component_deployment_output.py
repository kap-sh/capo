"""Generated from Smithy shape ``com.amazonaws.proton#CancelComponentDeploymentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_proton.errors import DeserializationError

if TYPE_CHECKING:
    import capo_proton.types.component


class CancelComponentDeploymentOutput(TypedDict, closed=True):
    component: "capo_proton.types.component.Component"
    """<p>The detailed data of the component with the deployment that is being canceled.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CancelComponentDeploymentOutput:
    out: CancelComponentDeploymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("component") is not None:
        import capo_proton.types.component

        out["component"] = capo_proton.types.component._deserialize_aws_json_1_0(
            data["component"]
        )
    else:
        raise DeserializationError("CancelComponentDeploymentOutput.component required")
    return out


def _redact_sensitive(value: CancelComponentDeploymentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "component" in value:
        import capo_proton.types.component

        out["component"] = capo_proton.types.component._redact_sensitive(
            value["component"]
        )
    return out
