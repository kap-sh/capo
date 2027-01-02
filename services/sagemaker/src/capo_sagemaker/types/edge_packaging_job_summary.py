"""Generated from Smithy shape ``com.amazonaws.sagemaker#EdgePackagingJobSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.edge_packaging_job_arn
    import capo_sagemaker.types.edge_packaging_job_status
    import capo_sagemaker.types.edge_version
    import capo_sagemaker.types.entity_name
    import capo_sagemaker.types.timestamp


class EdgePackagingJobSummary(TypedDict, closed=True):
    edge_packaging_job_arn: NotRequired[
        "capo_sagemaker.types.edge_packaging_job_arn.EdgePackagingJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the edge packaging job.</p>"""
    edge_packaging_job_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the edge packaging job.</p>"""
    edge_packaging_job_status: NotRequired[
        "capo_sagemaker.types.edge_packaging_job_status.EdgePackagingJobStatus"
    ]
    """<p>The status of the edge packaging job.</p>"""
    compilation_job_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the SageMaker Neo compilation job.</p>"""
    model_name: NotRequired["capo_sagemaker.types.entity_name.EntityName"]
    """<p>The name of the model.</p>"""
    model_version: NotRequired["capo_sagemaker.types.edge_version.EdgeVersion"]
    """<p>The version of the model.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of when the job was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp of when the edge packaging job was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EdgePackagingJobSummary:
    out: EdgePackagingJobSummary = {}  # type: ignore[typeddict-item]
    if data.get("EdgePackagingJobArn") is not None:
        out["edge_packaging_job_arn"] = data["EdgePackagingJobArn"]
    if data.get("EdgePackagingJobName") is not None:
        out["edge_packaging_job_name"] = data["EdgePackagingJobName"]
    if data.get("EdgePackagingJobStatus") is not None:
        import capo_sagemaker.types.edge_packaging_job_status

        out["edge_packaging_job_status"] = (
            capo_sagemaker.types.edge_packaging_job_status._deserialize_aws_json_1_1(
                data["EdgePackagingJobStatus"]
            )
        )
    if data.get("CompilationJobName") is not None:
        out["compilation_job_name"] = data["CompilationJobName"]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelVersion") is not None:
        out["model_version"] = data["ModelVersion"]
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
    return out
