"""Generated from Smithy shape ``com.amazonaws.bedrock#GetImportedModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.custom_model_units
    import capo_bedrock.types.imported_model_arn
    import capo_bedrock.types.imported_model_name
    import capo_bedrock.types.instruct_supported
    import capo_bedrock.types.job_name
    import capo_bedrock.types.kms_key_arn
    import capo_bedrock.types.model_data_source
    import capo_bedrock.types.model_import_job_arn
    import capo_bedrock.types.timestamp


class GetImportedModelResponse(TypedDict, closed=True):
    model_arn: NotRequired["capo_bedrock.types.imported_model_arn.ImportedModelArn"]
    """<p>The Amazon Resource Name (ARN) associated with this imported model.</p>"""
    model_name: NotRequired["capo_bedrock.types.imported_model_name.ImportedModelName"]
    """<p>The name of the imported model.</p>"""
    job_name: NotRequired["capo_bedrock.types.job_name.JobName"]
    """<p>Job name associated with the imported model.</p>"""
    job_arn: NotRequired["capo_bedrock.types.model_import_job_arn.ModelImportJobArn"]
    """<p>Job Amazon Resource Name (ARN) associated with the imported model.</p>"""
    model_data_source: NotRequired[
        "capo_bedrock.types.model_data_source.ModelDataSource"
    ]
    """<p>The data source for this imported model.</p>"""
    creation_time: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Creation time of the imported model.</p>"""
    model_architecture: NotRequired["str"]
    """<p>The architecture of the imported model.</p>"""
    model_kms_key_arn: NotRequired["capo_bedrock.types.kms_key_arn.KmsKeyArn"]
    """<p>The imported model is encrypted at rest using this key.</p>"""
    instruct_supported: NotRequired[
        "capo_bedrock.types.instruct_supported.InstructSupported"
    ]
    """<p>Specifies if the imported model supports converse.</p>"""
    custom_model_units: NotRequired[
        "capo_bedrock.types.custom_model_units.CustomModelUnits"
    ]
    """<p>Information about the hardware utilization for a single copy of the model.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetImportedModelResponse:
    out: GetImportedModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("modelArn") is not None:
        out["model_arn"] = data["modelArn"]
    if data.get("modelName") is not None:
        out["model_name"] = data["modelName"]
    if data.get("jobName") is not None:
        out["job_name"] = data["jobName"]
    if data.get("jobArn") is not None:
        out["job_arn"] = data["jobArn"]
    if data.get("modelDataSource") is not None:
        import capo_bedrock.types.model_data_source

        out["model_data_source"] = (
            capo_bedrock.types.model_data_source._deserialize_json(
                data["modelDataSource"]
            )
        )
    if data.get("creationTime") is not None:
        import capo_bedrock.types.timestamp

        out["creation_time"] = capo_bedrock.types.timestamp._deserialize_json(
            data["creationTime"]
        )
    if data.get("modelArchitecture") is not None:
        out["model_architecture"] = data["modelArchitecture"]
    if data.get("modelKmsKeyArn") is not None:
        out["model_kms_key_arn"] = data["modelKmsKeyArn"]
    if data.get("instructSupported") is not None:
        out["instruct_supported"] = data["instructSupported"]
    if data.get("customModelUnits") is not None:
        import capo_bedrock.types.custom_model_units

        out["custom_model_units"] = (
            capo_bedrock.types.custom_model_units._deserialize_json(
                data["customModelUnits"]
            )
        )
    return out
