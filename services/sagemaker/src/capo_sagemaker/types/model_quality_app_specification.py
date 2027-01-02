"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelQualityAppSpecification``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.container_entrypoint
    import capo_sagemaker.types.image_uri
    import capo_sagemaker.types.monitoring_container_arguments
    import capo_sagemaker.types.monitoring_environment_map
    import capo_sagemaker.types.monitoring_problem_type
    import capo_sagemaker.types.s3_uri


class ModelQualityAppSpecification(TypedDict, closed=True):
    image_uri: NotRequired["capo_sagemaker.types.image_uri.ImageUri"]
    """<p>The address of the container image that the monitoring job runs.</p>"""
    container_entrypoint: NotRequired[
        "capo_sagemaker.types.container_entrypoint.ContainerEntrypoint"
    ]
    """<p>Specifies the entrypoint for a container that the monitoring job runs.</p>"""
    container_arguments: NotRequired[
        "capo_sagemaker.types.monitoring_container_arguments.MonitoringContainerArguments"
    ]
    """<p>An array of arguments for the container used to run the monitoring job.</p>"""
    record_preprocessor_source_uri: NotRequired["capo_sagemaker.types.s3_uri.S3Uri"]
    """<p>An Amazon S3 URI to a script that is called per row prior to running analysis. It can base64 decode the payload and convert it into a flattened JSON so that the built-in container can use the converted data. Applicable only for the built-in (first party) containers.</p>"""
    post_analytics_processor_source_uri: NotRequired[
        "capo_sagemaker.types.s3_uri.S3Uri"
    ]
    """<p>An Amazon S3 URI to a script that is called after analysis has been performed. Applicable only for the built-in (first party) containers.</p>"""
    problem_type: NotRequired[
        "capo_sagemaker.types.monitoring_problem_type.MonitoringProblemType"
    ]
    """<p>The machine learning problem type of the model that the monitoring job monitors.</p>"""
    environment: NotRequired[
        "capo_sagemaker.types.monitoring_environment_map.MonitoringEnvironmentMap"
    ]
    """<p>Sets the environment variables in the container that the monitoring job runs.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ModelQualityAppSpecification) -> dict:
    out: dict = {}
    if "image_uri" in value:
        out["ImageUri"] = value["image_uri"]
    if "container_entrypoint" in value:
        import capo_sagemaker.types.container_entrypoint

        out["ContainerEntrypoint"] = (
            capo_sagemaker.types.container_entrypoint._serialize_aws_json_1_1(
                value["container_entrypoint"]
            )
        )
    if "container_arguments" in value:
        import capo_sagemaker.types.monitoring_container_arguments

        out["ContainerArguments"] = (
            capo_sagemaker.types.monitoring_container_arguments._serialize_aws_json_1_1(
                value["container_arguments"]
            )
        )
    if "record_preprocessor_source_uri" in value:
        out["RecordPreprocessorSourceUri"] = value["record_preprocessor_source_uri"]
    if "post_analytics_processor_source_uri" in value:
        out["PostAnalyticsProcessorSourceUri"] = value[
            "post_analytics_processor_source_uri"
        ]
    if "problem_type" in value:
        import capo_sagemaker.types.monitoring_problem_type

        out["ProblemType"] = (
            capo_sagemaker.types.monitoring_problem_type._serialize_aws_json_1_1(
                value["problem_type"]
            )
        )
    if "environment" in value:
        import capo_sagemaker.types.monitoring_environment_map

        out["Environment"] = (
            capo_sagemaker.types.monitoring_environment_map._serialize_aws_json_1_1(
                value["environment"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ModelQualityAppSpecification:
    out: ModelQualityAppSpecification = {}  # type: ignore[typeddict-item]
    if data.get("ImageUri") is not None:
        out["image_uri"] = data["ImageUri"]
    if data.get("ContainerEntrypoint") is not None:
        import capo_sagemaker.types.container_entrypoint

        out["container_entrypoint"] = (
            capo_sagemaker.types.container_entrypoint._deserialize_aws_json_1_1(
                data["ContainerEntrypoint"]
            )
        )
    if data.get("ContainerArguments") is not None:
        import capo_sagemaker.types.monitoring_container_arguments

        out["container_arguments"] = (
            capo_sagemaker.types.monitoring_container_arguments._deserialize_aws_json_1_1(
                data["ContainerArguments"]
            )
        )
    if data.get("RecordPreprocessorSourceUri") is not None:
        out["record_preprocessor_source_uri"] = data["RecordPreprocessorSourceUri"]
    if data.get("PostAnalyticsProcessorSourceUri") is not None:
        out["post_analytics_processor_source_uri"] = data[
            "PostAnalyticsProcessorSourceUri"
        ]
    if data.get("ProblemType") is not None:
        import capo_sagemaker.types.monitoring_problem_type

        out["problem_type"] = (
            capo_sagemaker.types.monitoring_problem_type._deserialize_aws_json_1_1(
                data["ProblemType"]
            )
        )
    if data.get("Environment") is not None:
        import capo_sagemaker.types.monitoring_environment_map

        out["environment"] = (
            capo_sagemaker.types.monitoring_environment_map._deserialize_aws_json_1_1(
                data["Environment"]
            )
        )
    return out
