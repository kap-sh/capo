"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeAIBenchmarkJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.ai_benchmark_job_arn
    import capo_sagemaker.types.ai_benchmark_job_status
    import capo_sagemaker.types.ai_benchmark_network_config
    import capo_sagemaker.types.ai_benchmark_output_result
    import capo_sagemaker.types.ai_benchmark_target
    import capo_sagemaker.types.ai_entity_name
    import capo_sagemaker.types.ai_resource_identifier
    import capo_sagemaker.types.failure_reason
    import capo_sagemaker.types.role_arn
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.timestamp


class DescribeAIBenchmarkJobResponse(TypedDict, closed=True):
    ai_benchmark_job_name: NotRequired[
        "capo_sagemaker.types.ai_entity_name.AIEntityName"
    ]
    """<p>The name of the AI benchmark job.</p>"""
    ai_benchmark_job_arn: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_arn.AIBenchmarkJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the AI benchmark job.</p>"""
    ai_benchmark_job_status: NotRequired[
        "capo_sagemaker.types.ai_benchmark_job_status.AIBenchmarkJobStatus"
    ]
    """<p>The status of the AI benchmark job.</p>"""
    failure_reason: NotRequired["capo_sagemaker.types.failure_reason.FailureReason"]
    """<p>If the benchmark job failed, the reason it failed.</p>"""
    benchmark_target: NotRequired[
        "capo_sagemaker.types.ai_benchmark_target.AIBenchmarkTarget"
    ]
    """<p>The target endpoint that was benchmarked.</p>"""
    output_config: NotRequired[
        "capo_sagemaker.types.ai_benchmark_output_result.AIBenchmarkOutputResult"
    ]
    """<p>The output configuration for the benchmark job, including the Amazon S3 output location and CloudWatch log information.</p>"""
    ai_workload_config_identifier: NotRequired[
        "capo_sagemaker.types.ai_resource_identifier.AIResourceIdentifier"
    ]
    """<p>The name or Amazon Resource Name (ARN) of the AI workload configuration used for this benchmark job.</p>"""
    role_arn: NotRequired["capo_sagemaker.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role used by the benchmark job.</p>"""
    network_config: NotRequired[
        "capo_sagemaker.types.ai_benchmark_network_config.AIBenchmarkNetworkConfig"
    ]
    """<p>The network configuration for the benchmark job.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the benchmark job was created.</p>"""
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the benchmark job started running.</p>"""
    end_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp that indicates when the benchmark job completed.</p>"""
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>The tags associated with the benchmark job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeAIBenchmarkJobResponse:
    out: DescribeAIBenchmarkJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("AIBenchmarkJobName") is not None:
        out["ai_benchmark_job_name"] = data["AIBenchmarkJobName"]
    if data.get("AIBenchmarkJobArn") is not None:
        out["ai_benchmark_job_arn"] = data["AIBenchmarkJobArn"]
    if data.get("AIBenchmarkJobStatus") is not None:
        import capo_sagemaker.types.ai_benchmark_job_status

        out["ai_benchmark_job_status"] = (
            capo_sagemaker.types.ai_benchmark_job_status._deserialize_aws_json_1_1(
                data["AIBenchmarkJobStatus"]
            )
        )
    if data.get("FailureReason") is not None:
        out["failure_reason"] = data["FailureReason"]
    if data.get("BenchmarkTarget") is not None:
        import capo_sagemaker.types.ai_benchmark_target

        out["benchmark_target"] = (
            capo_sagemaker.types.ai_benchmark_target._deserialize_aws_json_1_1(
                data["BenchmarkTarget"]
            )
        )
    if data.get("OutputConfig") is not None:
        import capo_sagemaker.types.ai_benchmark_output_result

        out["output_config"] = (
            capo_sagemaker.types.ai_benchmark_output_result._deserialize_aws_json_1_1(
                data["OutputConfig"]
            )
        )
    if data.get("AIWorkloadConfigIdentifier") is not None:
        out["ai_workload_config_identifier"] = data["AIWorkloadConfigIdentifier"]
    if data.get("RoleArn") is not None:
        out["role_arn"] = data["RoleArn"]
    if data.get("NetworkConfig") is not None:
        import capo_sagemaker.types.ai_benchmark_network_config

        out["network_config"] = (
            capo_sagemaker.types.ai_benchmark_network_config._deserialize_aws_json_1_1(
                data["NetworkConfig"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    if data.get("EndTime") is not None:
        import capo_sagemaker.types.timestamp

        out["end_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndTime"]
        )
    if data.get("Tags") is not None:
        import capo_sagemaker.types.tag_list

        out["tags"] = capo_sagemaker.types.tag_list._deserialize_aws_json_1_1(
            data["Tags"]
        )
    return out
