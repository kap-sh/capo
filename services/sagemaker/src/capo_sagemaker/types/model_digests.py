"""Generated from Smithy shape ``com.amazonaws.sagemaker#ModelDigests``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.artifact_digest


class ModelDigests(TypedDict, closed=True):
    artifact_digest: NotRequired["capo_sagemaker.types.artifact_digest.ArtifactDigest"]
    """<p>Provides a hash value that uniquely identifies the stored model artifacts.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModelDigests:
    out: ModelDigests = {}  # type: ignore[typeddict-item]
    if data.get("ArtifactDigest") is not None:
        out["artifact_digest"] = data["ArtifactDigest"]
    return out
