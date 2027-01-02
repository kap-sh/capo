"""Generated from Smithy shape ``com.amazonaws.proton#DeleteDeploymentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_proton.types.deployment


class DeleteDeploymentOutput(TypedDict, closed=True):
    deployment: NotRequired["capo_proton.types.deployment.Deployment"]
    """<p>The detailed data of the deployment being deleted.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DeleteDeploymentOutput:
    out: DeleteDeploymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("deployment") is not None:
        import capo_proton.types.deployment

        out["deployment"] = capo_proton.types.deployment._deserialize_aws_json_1_0(
            data["deployment"]
        )
    return out


def _redact_sensitive(value: DeleteDeploymentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "deployment" in value:
        import capo_proton.types.deployment

        out["deployment"] = capo_proton.types.deployment._redact_sensitive(
            value["deployment"]
        )
    return out
