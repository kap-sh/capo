"""Generated from Smithy shape ``com.amazonaws.codepipeline#ArtifactList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.artifact

ArtifactList: TypeAlias = list["capo_codepipeline.types.artifact.Artifact"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ArtifactList:
    import capo_codepipeline.types.artifact

    out: ArtifactList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.artifact._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ArtifactList:
    import capo_codepipeline.types.artifact

    out: ArtifactList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.artifact._deserialize_cbor(item))
    return out
