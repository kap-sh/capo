"""Generated from Smithy shape ``com.amazonaws.codepipeline#PipelineVariableList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.pipeline_variable

PipelineVariableList: TypeAlias = list[
    "capo_codepipeline.types.pipeline_variable.PipelineVariable"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PipelineVariableList) -> list:
    import capo_codepipeline.types.pipeline_variable

    out: list = []
    for item in value:
        out.append(
            capo_codepipeline.types.pipeline_variable._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PipelineVariableList) -> list:
    import capo_codepipeline.types.pipeline_variable

    out: list = []
    for item in value:
        out.append(capo_codepipeline.types.pipeline_variable._serialize_cbor(item))
    return out
