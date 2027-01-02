"""Generated from Smithy shape ``com.amazonaws.codepipeline#ResolvedPipelineVariableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.resolved_pipeline_variable

ResolvedPipelineVariableList: TypeAlias = list[
    "capo_codepipeline.types.resolved_pipeline_variable.ResolvedPipelineVariable"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ResolvedPipelineVariableList:
    import capo_codepipeline.types.resolved_pipeline_variable

    out: ResolvedPipelineVariableList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.resolved_pipeline_variable._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ResolvedPipelineVariableList:
    import capo_codepipeline.types.resolved_pipeline_variable

    out: ResolvedPipelineVariableList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.resolved_pipeline_variable._deserialize_cbor(item)
        )
    return out
