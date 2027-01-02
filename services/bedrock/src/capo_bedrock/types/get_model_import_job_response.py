"""Generated from Smithy shape ``com.amazonaws.bedrock#GetModelImportJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.error_message
    import capo_bedrock.types.imported_model_arn
    import capo_bedrock.types.imported_model_name
    import capo_bedrock.types.job_name
    import capo_bedrock.types.kms_key_arn
    import capo_bedrock.types.model_data_source
    import capo_bedrock.types.model_import_job_arn
    import capo_bedrock.types.model_import_job_status
    import capo_bedrock.types.role_arn
    import capo_bedrock.types.timestamp
    import capo_bedrock.types.vpc_config


class GetModelImportJobResponse(TypedDict, closed=True):
    job_arn: NotRequired["capo_bedrock.types.model_import_job_arn.ModelImportJobArn"]
    """<p>The Amazon Resource Name (ARN) of the import job.</p>"""
    job_name: NotRequired["capo_bedrock.types.job_name.JobName"]
    """<p>The name of the import job.</p>"""
    imported_model_name: NotRequired[
        "capo_bedrock.types.imported_model_name.ImportedModelName"
    ]
    """<p>The name of the imported model.</p>"""
    imported_model_arn: NotRequired[
        "capo_bedrock.types.imported_model_arn.ImportedModelArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the imported model.</p>"""
    role_arn: NotRequired["capo_bedrock.types.role_arn.RoleArn"]
    """<p>The Amazon Resource Name (ARN) of the IAM role associated with this job.</p>"""
    model_data_source: NotRequired[
        "capo_bedrock.types.model_data_source.ModelDataSource"
    ]
    """<p>The data source for the imported model.</p>"""
    status: NotRequired[
        "capo_bedrock.types.model_import_job_status.ModelImportJobStatus"
    ]
    """<p>The status of the job. A successful job transitions from in-progress to completed when the imported model is ready to use. If the job failed, the failure message contains information about why the job failed.</p>"""
    failure_message: NotRequired["capo_bedrock.types.error_message.ErrorMessage"]
    """<p>Information about why the import job failed.</p>"""
    creation_time: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>The time the resource was created.</p>"""
    last_modified_time: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Time the resource was last modified.</p>"""
    end_time: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Time that the resource transitioned to terminal state.</p>"""
    vpc_config: NotRequired["capo_bedrock.types.vpc_config.VpcConfig"]
    """<p>The Virtual Private Cloud (VPC) configuration of the import model job.</p>"""
    imported_model_kms_key_arn: NotRequired["capo_bedrock.types.kms_key_arn.KmsKeyArn"]
    """<p>The imported model is encrypted at rest using this key.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetModelImportJobResponse:
    out: GetModelImportJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("importedModelName") is not None:
        out["imported_model_name"] = data["importedModelName"]
    if data.get("importedModelArn") is not None:
        out["imported_model_arn"] = data["importedModelArn"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("modelDataSource") is not None:
        import capo_bedrock.types.model_data_source

        out["model_data_source"] = (
            capo_bedrock.types.model_data_source._deserialize_json(
                data["modelDataSource"]
            )
        )
    if data.get("status") is not None:
        import capo_bedrock.types.model_import_job_status

        out["status"] = capo_bedrock.types.model_import_job_status._deserialize_json(
            data["status"]
        )
    if data.get("failureMessage") is not None:
        out["failure_message"] = data["failureMessage"]
    if data.get("creationTime") is not None:
        import capo_bedrock.types.timestamp

        out["creation_time"] = capo_bedrock.types.timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("lastModifiedTime") is not None:
        import capo_bedrock.types.timestamp

        out["last_modified_time"] = capo_bedrock.types.timestamp._deserialize_json(
            data["lastModifiedTime"]
        )
    if data.get("endTime") is not None:
        import capo_bedrock.types.timestamp

        out["end_time"] = capo_bedrock.types.timestamp._deserialize_json(
            data["endTime"]
        )
    if data.get("vpcConfig") is not None:
        import capo_bedrock.types.vpc_config

        out["vpc_config"] = capo_bedrock.types.vpc_config._deserialize_json(
            data["vpcConfig"]
        )
    if data.get("importedModelKmsKeyArn") is not None:
        out["imported_model_kms_key_arn"] = data["importedModelKmsKeyArn"]
    return out
