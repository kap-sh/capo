"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteArtifactResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_arn


class DeleteArtifactResponse(TypedDict, closed=True):
    artifact_arn: NotRequired["capo_sagemaker.types.artifact_arn.ArtifactArn"]
    """<p>The Amazon Resource Name (ARN) of the artifact.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeleteArtifactResponse:
    out: DeleteArtifactResponse = {}  # type: ignore[typeddict-item]
    if data.get("ArtifactArn") is not None:
        out["artifact_arn"] = data["ArtifactArn"]
    return out
