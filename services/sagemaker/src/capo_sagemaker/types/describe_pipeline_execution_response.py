"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribePipelineExecutionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.m_lflow_configuration
    import capo_sagemaker.types.parallelism_configuration
    import capo_sagemaker.types.pipeline_arn
    import capo_sagemaker.types.pipeline_execution_arn
    import capo_sagemaker.types.pipeline_execution_description
    import capo_sagemaker.types.pipeline_execution_failure_reason
    import capo_sagemaker.types.pipeline_execution_name
    import capo_sagemaker.types.pipeline_execution_status
    import capo_sagemaker.types.pipeline_experiment_config
    import capo_sagemaker.types.pipeline_version_alias_list
    import capo_sagemaker.types.pipeline_version_id
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.selective_execution_config
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class DescribePipelineExecutionResponse(TypedDict, closed=True):
    pipeline_arn: NotRequired["capo_sagemaker.types.pipeline_arn.PipelineArn"]
    """<p>The Amazon Resource Name (ARN) of the pipeline.</p>"""
    pipeline_execution_arn: NotRequired[
        "capo_sagemaker.types.pipeline_execution_arn.PipelineExecutionArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the pipeline execution.</p>"""
    pipeline_execution_display_name: NotRequired[
        "capo_sagemaker.types.pipeline_execution_name.PipelineExecutionName"
    ]
    """<p>The display name of the pipeline execution.</p>"""
    pipeline_execution_status: NotRequired[
        "capo_sagemaker.types.pipeline_execution_status.PipelineExecutionStatus"
    ]
    """<p>The status of the pipeline execution.</p>"""
    pipeline_execution_description: NotRequired[
        "capo_sagemaker.types.pipeline_execution_description.PipelineExecutionDescription"
    ]
    """<p>The description of the pipeline execution.</p>"""
    pipeline_experiment_config: NotRequired[
        "capo_sagemaker.types.pipeline_experiment_config.PipelineExperimentConfig"
    ]
    failure_reason: NotRequired[
        "capo_sagemaker.types.pipeline_execution_failure_reason.PipelineExecutionFailureReason"
    ]
    """<p>If the execution failed, a message describing why.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the pipeline execution was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The time when the pipeline execution was modified last.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    last_modified_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]
    parallelism_configuration: NotRequired[
        "capo_sagemaker.types.parallelism_configuration.ParallelismConfiguration"
    ]
    """<p>The parallelism configuration applied to the pipeline.</p>"""
    selective_execution_config: NotRequired[
        "capo_sagemaker.types.selective_execution_config.SelectiveExecutionConfig"
    ]
    """<p>The selective execution configuration applied to the pipeline run.</p>"""
    pipeline_version_id: NotRequired[
        "capo_sagemaker.types.pipeline_version_id.PipelineVersionId"
    ]
    """<p>The ID of the pipeline version.</p>"""
    m_lflow_config: NotRequired[
        "capo_sagemaker.types.m_lflow_configuration.MLflowConfiguration"
    ]
    """<p> The MLflow configuration of the pipeline execution. </p>"""
    pipeline_version_aliases: NotRequired[
        "capo_sagemaker.types.pipeline_version_alias_list.PipelineVersionAliasList"
    ]
    """<p>The aliases currently assigned to the pipeline version that the execution ran.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role that the execution uses. SageMaker returns this value only for executions of pipelines that Amazon Web Services manages.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribePipelineExecutionResponse:
    out: DescribePipelineExecutionResponse = {}  # type: ignore[typeddict-item]
    if data.get("PipelineArn") is not None:
        out["pipeline_arn"] = data["PipelineArn"]
    if data.get("PipelineExecutionArn") is not None:
        out["pipeline_execution_arn"] = data["PipelineExecutionArn"]
    if data.get("PipelineExecutionDisplayName") is not None:
        out["pipeline_execution_display_name"] = data["PipelineExecutionDisplayName"]
    if data.get("PipelineExecutionStatus") is not None:
        import capo_sagemaker.types.pipeline_execution_status

        out["pipeline_execution_status"] = (
            capo_sagemaker.types.pipeline_execution_status._deserialize_aws_json_1_1(
                data["PipelineExecutionStatus"]
            )
        )
    if data.get("PipelineExecutionDescription") is not None:
        out["pipeline_execution_description"] = data["PipelineExecutionDescription"]
    if data.get("PipelineExperimentConfig") is not None:
        import capo_sagemaker.types.pipeline_experiment_config

        out["pipeline_experiment_config"] = (
            capo_sagemaker.types.pipeline_experiment_config._deserialize_aws_json_1_1(
                data["PipelineExperimentConfig"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("LastModifiedTime") is not None:
        import capo_sagemaker.types.timestamp

        out["last_modified_time"] = (
            capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
                data["LastModifiedTime"]
            )
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    if data.get("LastModifiedBy") is not None:
        import capo_sagemaker.types.user_context

        out["last_modified_by"] = (
            capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
                data["LastModifiedBy"]
            )
        )
    if data.get("ParallelismConfiguration") is not None:
        import capo_sagemaker.types.parallelism_configuration

        out["parallelism_configuration"] = (
            capo_sagemaker.types.parallelism_configuration._deserialize_aws_json_1_1(
                data["ParallelismConfiguration"]
            )
        )
    if data.get("SelectiveExecutionConfig") is not None:
        import capo_sagemaker.types.selective_execution_config

        out["selective_execution_config"] = (
            capo_sagemaker.types.selective_execution_config._deserialize_aws_json_1_1(
                data["SelectiveExecutionConfig"]
            )
        )
    if data.get("PipelineVersionId") is not None:
        out["pipeline_version_id"] = data["PipelineVersionId"]
    if data.get("MLflowConfig") is not None:
        import capo_sagemaker.types.m_lflow_configuration

        out["m_lflow_config"] = (
            capo_sagemaker.types.m_lflow_configuration._deserialize_aws_json_1_1(
                data["MLflowConfig"]
            )
        )
    if data.get("PipelineVersionAliases") is not None:
        import capo_sagemaker.types.pipeline_version_alias_list

        out["pipeline_version_aliases"] = (
            capo_sagemaker.types.pipeline_version_alias_list._deserialize_aws_json_1_1(
                data["PipelineVersionAliases"]
            )
        )
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    return out
