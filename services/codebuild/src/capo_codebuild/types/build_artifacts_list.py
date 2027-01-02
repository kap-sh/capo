"""Generated from Smithy shape ``com.amazonaws.codebuild#BuildArtifactsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.build_artifacts

BuildArtifactsList: TypeAlias = list[
    "capo_codebuild.types.build_artifacts.BuildArtifacts"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BuildArtifactsList:
    import capo_codebuild.types.build_artifacts

    out: BuildArtifactsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.build_artifacts._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuildArtifactsList:
    import capo_codebuild.types.build_artifacts

    out: BuildArtifactsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.build_artifacts._deserialize_cbor(item))
    return out
