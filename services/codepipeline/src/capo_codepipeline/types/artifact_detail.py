"""Generated from Smithy shape ``com.amazonaws.codepipeline#ArtifactDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.artifact_name
    import capo_codepipeline.types.s3_location


class ArtifactDetail(TypedDict, closed=True):
    name: NotRequired["capo_codepipeline.types.artifact_name.ArtifactName"]
    """<p>The artifact object name for the action execution.</p>"""
    s3location: NotRequired["capo_codepipeline.types.s3_location.S3Location"]
    """<p>The Amazon S3 artifact location for the action execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ArtifactDetail:
    out: ArtifactDetail = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("s3location") is not None:
        import capo_codepipeline.types.s3_location

        out["s3location"] = (
            capo_codepipeline.types.s3_location._deserialize_aws_json_1_1(
                data["s3location"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ArtifactDetail:
    out: ArtifactDetail = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("s3location") is not None:
        import capo_codepipeline.types.s3_location

        out["s3location"] = capo_codepipeline.types.s3_location._deserialize_cbor(
            data["s3location"]
        )
    return out
