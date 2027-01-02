"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentContainerSpecificationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.container_metrics_config
    import capo_sagemaker.types.deployed_image
    import capo_sagemaker.types.environment_map
    import capo_sagemaker.types.url


class InferenceComponentContainerSpecificationSummary(TypedDict, closed=True):
    deployed_image: NotRequired["capo_sagemaker.types.deployed_image.DeployedImage"]
    artifact_url: NotRequired["capo_sagemaker.types.url.Url"]
    """<p>The Amazon S3 path where the model artifacts are stored.</p>"""
    environment: NotRequired["capo_sagemaker.types.environment_map.EnvironmentMap"]
    """<p>The environment variables to set in the Docker container.</p>"""
    container_metrics_config: NotRequired[
        "capo_sagemaker.types.container_metrics_config.ContainerMetricsConfig"
    ]
    """<p>The container metrics scraping configuration for this inference component, including the metrics endpoint path and publishing frequency.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> InferenceComponentContainerSpecificationSummary:
    out: InferenceComponentContainerSpecificationSummary = {}  # type: ignore[typeddict-item]
    if data.get("DeployedImage") is not None:
        import capo_sagemaker.types.deployed_image

        out["deployed_image"] = (
            capo_sagemaker.types.deployed_image._deserialize_aws_json_1_1(
                data["DeployedImage"]
            )
        )
    if data.get("ArtifactUrl") is not None:
        out["artifact_url"] = data["ArtifactUrl"]
    if data.get("Environment") is not None:
        import capo_sagemaker.types.environment_map

        out["environment"] = (
            capo_sagemaker.types.environment_map._deserialize_aws_json_1_1(
                data["Environment"]
            )
        )
    if data.get("ContainerMetricsConfig") is not None:
        import capo_sagemaker.types.container_metrics_config

        out["container_metrics_config"] = (
            capo_sagemaker.types.container_metrics_config._deserialize_aws_json_1_1(
                data["ContainerMetricsConfig"]
            )
        )
    return out
