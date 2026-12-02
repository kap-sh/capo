"""Generated from Smithy shape ``com.amazonaws.amplifygen3#CreateDeploymentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_arn
    import capo_amplifygen3.types.deployment_id
    import capo_amplifygen3.types.deployment_status


class CreateDeploymentResponse(TypedDict, closed=True):
    deployment_id: "capo_amplifygen3.types.deployment_id.DeploymentId"
    """<p>The ID of the deployment.</p>"""
    deployment_arn: "capo_amplifygen3.types.deployment_arn.DeploymentArn"
    """<p>The Amazon Resource Name (ARN) of the deployment.</p>"""
    status: "capo_amplifygen3.types.deployment_status.DeploymentStatus"
    """<p>The status of the deployment.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateDeploymentResponse) -> dict:
    out: dict = {}
    out["DeploymentId"] = value["deployment_id"]
    out["DeploymentArn"] = value["deployment_arn"]
    import capo_amplifygen3.types.deployment_status

    out["Status"] = capo_amplifygen3.types.deployment_status.serialize_json(
        value["status"]
    )
    return out


def deserialize_json(data: dict) -> CreateDeploymentResponse:
    out: CreateDeploymentResponse = {}  # type: ignore[typeddict-item]
    if data.get("DeploymentId") is not None:
        out["deployment_id"] = data["DeploymentId"]
    else:
        out["deployment_id"] = ""
    if data.get("DeploymentArn") is not None:
        out["deployment_arn"] = data["DeploymentArn"]
    else:
        out["deployment_arn"] = ""
    if data.get("Status") is not None:
        import capo_amplifygen3.types.deployment_status

        out["status"] = capo_amplifygen3.types.deployment_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_amplifygen3.types.deployment_status.DeploymentStatus", ""
        )
    return out
