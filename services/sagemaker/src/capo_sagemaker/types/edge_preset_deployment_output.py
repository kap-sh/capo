"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgePresetDeploymentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_preset_deployment_artifact
    import capo_sagemaker.types.edge_preset_deployment_status
    import capo_sagemaker.types.edge_preset_deployment_type
    import capo_sagemaker.types.string


class EdgePresetDeploymentOutput(TypedDict, closed=True):
    type: NotRequired[
        "capo_sagemaker.types.edge_preset_deployment_type.EdgePresetDeploymentType"
    ]
    """<p>The deployment type created by SageMaker Edge Manager. Currently only supports Amazon Web Services IoT Greengrass Version 2 components.</p>"""
    artifact: NotRequired[
        "capo_sagemaker.types.edge_preset_deployment_artifact.EdgePresetDeploymentArtifact"
    ]
    """<p>The Amazon Resource Name (ARN) of the generated deployable resource.</p>"""
    status: NotRequired[
        "capo_sagemaker.types.edge_preset_deployment_status.EdgePresetDeploymentStatus"
    ]
    """<p>The status of the deployable resource.</p>"""
    status_message: NotRequired["capo_sagemaker.types.string.String"]
    """<p>Returns a message describing the status of the deployed resource.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EdgePresetDeploymentOutput:
    out: EdgePresetDeploymentOutput = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_sagemaker.types.edge_preset_deployment_type

        out["type"] = (
            capo_sagemaker.types.edge_preset_deployment_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Artifact") is not None:
        out["artifact"] = data["Artifact"]
    if data.get("Status") is not None:
        import capo_sagemaker.types.edge_preset_deployment_status

        out["status"] = (
            capo_sagemaker.types.edge_preset_deployment_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    return out
