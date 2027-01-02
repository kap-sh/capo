"""Generated from Smithy shape ``com.amazonaws.sagemaker#ArtifactSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_arn
    import capo_sagemaker.types.artifact_source
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp


class ArtifactSummary(TypedDict, closed=True):
    artifact_arn: NotRequired["capo_sagemaker.types.artifact_arn.ArtifactArn"]
    """<p>The Amazon Resource Name (ARN) of the artifact.</p>"""
    artifact_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the artifact.</p>"""
    source: NotRequired["capo_sagemaker.types.artifact_source.ArtifactSource"]
    """<p>The source of the artifact.</p>"""
    artifact_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The type of the artifact.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the artifact was created.</p>"""
    last_modified_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the artifact was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ArtifactSummary:
    out: ArtifactSummary = {}  # type: ignore[typeddict-item]
    if data.get("ArtifactArn") is not None:
        out["artifact_arn"] = data["ArtifactArn"]
    if data.get("ArtifactName") is not None:
        out["artifact_name"] = data["ArtifactName"]
    if data.get("Source") is not None:
        import capo_sagemaker.types.artifact_source

        out["source"] = capo_sagemaker.types.artifact_source._deserialize_aws_json_1_1(
            data["Source"]
        )
    if data.get("ArtifactType") is not None:
        out["artifact_type"] = data["ArtifactType"]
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
