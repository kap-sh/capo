"""Generated from Smithy shape ``com.amazonaws.codebuild#BuildSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.build_summary

BuildSummaries: TypeAlias = list["capo_codebuild.types.build_summary.BuildSummary"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BuildSummaries:
    import capo_codebuild.types.build_summary

    out: BuildSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.build_summary._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuildSummaries:
    import capo_codebuild.types.build_summary

    out: BuildSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.build_summary._deserialize_cbor(item))
    return out
