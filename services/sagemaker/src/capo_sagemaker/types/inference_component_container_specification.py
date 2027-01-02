"""Generated from Smithy shape ``com.amazonaws.sagemaker#InferenceComponentContainerSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.container_image
    import capo_sagemaker.types.container_metrics_config
    import capo_sagemaker.types.environment_map
    import capo_sagemaker.types.url


class InferenceComponentContainerSpecification(TypedDict, closed=True):
    image: NotRequired["capo_sagemaker.types.container_image.ContainerImage"]
    """<p>The Amazon Elastic Container Registry (Amazon ECR) path where the Docker image for the model is stored.</p>"""
    artifact_url: NotRequired["capo_sagemaker.types.url.Url"]
    """<p>The Amazon S3 path where the model artifacts, which result from model training, are stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix).</p>"""
    environment: NotRequired["capo_sagemaker.types.environment_map.EnvironmentMap"]
    """<p>The environment variables to set in the Docker container. Each key and value in the Environment string-to-string map can have length of up to 1024. We support up to 16 entries in the map.</p>"""
    container_metrics_config: NotRequired[
        "capo_sagemaker.types.container_metrics_config.ContainerMetricsConfig"
    ]
    """<p>The configuration for container metrics scraping. Specifies the metrics endpoint path and publishing frequency for the inference component's container. If not specified when <code>EnableDetailedObservability</code> is <code>True</code>, the default path <code>/metrics</code> on port <code>8080</code> is used. For first-party and Deep Learning Containers (DLC), the endpoint path is determined automatically and this configuration is optional.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceComponentContainerSpecification) -> dict:
    out: dict = {}
    if "image" in value:
        out["Image"] = value["image"]
    if "artifact_url" in value:
        out["ArtifactUrl"] = value["artifact_url"]
    if "environment" in value:
        import capo_sagemaker.types.environment_map

        out["Environment"] = (
            capo_sagemaker.types.environment_map._serialize_aws_json_1_1(
                value["environment"]
            )
        )
    if "container_metrics_config" in value:
        import capo_sagemaker.types.container_metrics_config

        out["ContainerMetricsConfig"] = (
            capo_sagemaker.types.container_metrics_config._serialize_aws_json_1_1(
                value["container_metrics_config"]
            )
        )
    return out
