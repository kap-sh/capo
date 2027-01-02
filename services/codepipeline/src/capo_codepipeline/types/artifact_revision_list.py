"""Generated from Smithy shape ``com.amazonaws.codepipeline#ArtifactRevisionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.artifact_revision

ArtifactRevisionList: TypeAlias = list[
    "capo_codepipeline.types.artifact_revision.ArtifactRevision"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ArtifactRevisionList:
    import capo_codepipeline.types.artifact_revision

    out: ArtifactRevisionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.artifact_revision._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ArtifactRevisionList:
    import capo_codepipeline.types.artifact_revision

    out: ArtifactRevisionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.artifact_revision._deserialize_cbor(item))
    return out
