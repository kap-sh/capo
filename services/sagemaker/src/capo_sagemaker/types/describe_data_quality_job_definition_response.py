"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeDataQualityJobDefinitionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.data_quality_app_specification
    import capo_sagemaker.types.data_quality_baseline_config
    import capo_sagemaker.types.data_quality_job_input
    import capo_sagemaker.types.monitoring_job_definition_arn
    import capo_sagemaker.types.monitoring_job_definition_name
    import capo_sagemaker.types.monitoring_network_config
    import capo_sagemaker.types.monitoring_output_config
    import capo_sagemaker.types.monitoring_resources
    import capo_sagemaker.types.monitoring_stopping_condition
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.timestamp


class DescribeDataQualityJobDefinitionResponse(TypedDict, closed=True):
    job_definition_arn: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_arn.MonitoringJobDefinitionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the data quality monitoring job definition.</p>"""
    job_definition_name: NotRequired[
        "capo_sagemaker.types.monitoring_job_definition_name.MonitoringJobDefinitionName"
    ]
    """<p>The name of the data quality monitoring job definition.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time that the data quality monitoring job definition was created.</p>"""
    data_quality_baseline_config: NotRequired[
        "capo_sagemaker.types.data_quality_baseline_config.DataQualityBaselineConfig"
    ]
    """<p>The constraints and baselines for the data quality monitoring job definition.</p>"""
    data_quality_app_specification: NotRequired[
        "capo_sagemaker.types.data_quality_app_specification.DataQualityAppSpecification"
    ]
    """<p>Information about the container that runs the data quality monitoring job.</p>"""
    data_quality_job_input: NotRequired[
        "capo_sagemaker.types.data_quality_job_input.DataQualityJobInput"
    ]
    """<p>The list of inputs for the data quality monitoring job. Currently endpoints are supported.</p>"""
    data_quality_job_output_config: NotRequired[
        "capo_sagemaker.types.monitoring_output_config.MonitoringOutputConfig"
    ]
    job_resources: NotRequired[
        "capo_sagemaker.types.monitoring_resources.MonitoringResources"
    ]
    network_config: NotRequired[
        "capo_sagemaker.types.monitoring_network_config.MonitoringNetworkConfig"
    ]
    """<p>The networking configuration for the data quality monitoring job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of an IAM role that Amazon SageMaker AI can assume to perform tasks on your behalf.</p>"""
    stopping_condition: NotRequired[
        "capo_sagemaker.types.monitoring_stopping_condition.MonitoringStoppingCondition"
    ]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeDataQualityJobDefinitionResponse:
    out: DescribeDataQualityJobDefinitionResponse = {}  # type: ignore[typeddict-item]
    if data.get("JobDefinitionArn") is not None:
        out["job_definition_arn"] = data["JobDefinitionArn"]
    if data.get("JobDefinitionName") is not None:
        out["job_definition_name"] = data["JobDefinitionName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("DataQualityBaselineConfig") is not None:
        import capo_sagemaker.types.data_quality_baseline_config

        out["data_quality_baseline_config"] = (
            capo_sagemaker.types.data_quality_baseline_config._deserialize_aws_json_1_1(
                data["DataQualityBaselineConfig"]
            )
        )
    if data.get("DataQualityAppSpecification") is not None:
        import capo_sagemaker.types.data_quality_app_specification

        out["data_quality_app_specification"] = (
            capo_sagemaker.types.data_quality_app_specification._deserialize_aws_json_1_1(
                data["DataQualityAppSpecification"]
            )
        )
    if data.get("DataQualityJobInput") is not None:
        import capo_sagemaker.types.data_quality_job_input

        out["data_quality_job_input"] = (
            capo_sagemaker.types.data_quality_job_input._deserialize_aws_json_1_1(
                data["DataQualityJobInput"]
            )
        )
    if data.get("DataQualityJobOutputConfig") is not None:
        import capo_sagemaker.types.monitoring_output_config

        out["data_quality_job_output_config"] = (
            capo_sagemaker.types.monitoring_output_config._deserialize_aws_json_1_1(
                data["DataQualityJobOutputConfig"]
            )
        )
    if data.get("JobResources") is not None:
        import capo_sagemaker.types.monitoring_resources

        out["job_resources"] = (
            capo_sagemaker.types.monitoring_resources._deserialize_aws_json_1_1(
                data["JobResources"]
            )
        )
    if data.get("NetworkConfig") is not None:
        import capo_sagemaker.types.monitoring_network_config

        out["network_config"] = (
            capo_sagemaker.types.monitoring_network_config._deserialize_aws_json_1_1(
                data["NetworkConfig"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("StoppingCondition") is not None:
        import capo_sagemaker.types.monitoring_stopping_condition

        out["stopping_condition"] = (
            capo_sagemaker.types.monitoring_stopping_condition._deserialize_aws_json_1_1(
                data["StoppingCondition"]
            )
        )
    return out
