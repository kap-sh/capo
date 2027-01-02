"""Generated from Smithy shape ``com.amazonaws.codebuild#CodeCoverages``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.code_coverage

CodeCoverages: TypeAlias = list["capo_codebuild.types.code_coverage.CodeCoverage"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CodeCoverages:
    import capo_codebuild.types.code_coverage

    out: CodeCoverages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.code_coverage._deserialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> CodeCoverages:
    import capo_codebuild.types.code_coverage

    out: CodeCoverages = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.code_coverage._deserialize_cbor(item))
    return out
