"""Generated from Smithy shape ``com.amazonaws.codepipeline#PipelineList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.pipeline_summary

PipelineList: TypeAlias = list[
    "capo_codepipeline.types.pipeline_summary.PipelineSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> PipelineList:
    import capo_codepipeline.types.pipeline_summary

    out: PipelineList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.pipeline_summary._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> PipelineList:
    import capo_codepipeline.types.pipeline_summary

    out: PipelineList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codepipeline.types.pipeline_summary._deserialize_cbor(item))
    return out
