"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteArtifactRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_arn
    import capo_sagemaker.types.artifact_source


class DeleteArtifactRequest(TypedDict, closed=True):
    artifact_arn: NotRequired["capo_sagemaker.types.artifact_arn.ArtifactArn"]
    """<p>The Amazon Resource Name (ARN) of the artifact to delete.</p>"""
    source: NotRequired["capo_sagemaker.types.artifact_source.ArtifactSource"]
    """<p>The URI of the source.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteArtifactRequest) -> dict:
    out: dict = {}
    if "artifact_arn" in value:
        out["ArtifactArn"] = value["artifact_arn"]
    if "source" in value:
        import capo_sagemaker.types.artifact_source

        out["Source"] = capo_sagemaker.types.artifact_source._serialize_aws_json_1_1(
            value["source"]
        )
    return out
