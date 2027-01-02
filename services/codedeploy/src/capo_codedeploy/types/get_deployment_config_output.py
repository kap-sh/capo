"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetDeploymentConfigOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.deployment_config_info


class GetDeploymentConfigOutput(TypedDict, closed=True):
    deployment_config_info: NotRequired[
        "capo_codedeploy.types.deployment_config_info.DeploymentConfigInfo"
    ]
    """<p>Information about the deployment configuration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDeploymentConfigOutput:
    out: GetDeploymentConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("deploymentConfigInfo") is not None:
        import capo_codedeploy.types.deployment_config_info

        out["deployment_config_info"] = (
            capo_codedeploy.types.deployment_config_info._deserialize_aws_json_1_1(
                data["deploymentConfigInfo"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetDeploymentConfigOutput:
    out: GetDeploymentConfigOutput = {}  # type: ignore[typeddict-item]
    if data.get("deploymentConfigInfo") is not None:
        import capo_codedeploy.types.deployment_config_info

        out["deployment_config_info"] = (
            capo_codedeploy.types.deployment_config_info._deserialize_cbor(
                data["deploymentConfigInfo"]
            )
        )
    return out
