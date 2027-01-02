"""Generated from Smithy shape ``com.amazonaws.codedeploy#CreateDeploymentGroupOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_group_id


class CreateDeploymentGroupOutput(TypedDict, closed=True):
    deployment_group_id: NotRequired[
        "capo_codedeploy.types.deployment_group_id.DeploymentGroupId"
    ]
    """<p>A unique deployment group ID.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDeploymentGroupOutput:
    out: CreateDeploymentGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("deploymentGroupId") is not None:
        out["deployment_group_id"] = data["deploymentGroupId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateDeploymentGroupOutput:
    out: CreateDeploymentGroupOutput = {}  # type: ignore[typeddict-item]
    if data.get("deploymentGroupId") is not None:
        out["deployment_group_id"] = data["deploymentGroupId"]
    return out
