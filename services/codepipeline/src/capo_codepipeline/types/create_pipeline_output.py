"""Generated from Smithy shape ``com.amazonaws.codepipeline#CreatePipelineOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.pipeline_declaration
    import capo_codepipeline.types.tag_list


class CreatePipelineOutput(TypedDict, closed=True):
    pipeline: NotRequired[
        "capo_codepipeline.types.pipeline_declaration.PipelineDeclaration"
    ]
    """<p>Represents the structure of actions and stages to be performed in the pipeline. </p>"""
    tags: NotRequired["capo_codepipeline.types.tag_list.TagList"]
    """<p>Specifies the tags applied to the pipeline.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePipelineOutput:
    out: CreatePipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("pipeline") is not None:
        import capo_codepipeline.types.pipeline_declaration

        out["pipeline"] = (
            capo_codepipeline.types.pipeline_declaration._deserialize_aws_json_1_1(
                data["pipeline"]
            )
        )
    if data.get("tags") is not None:
        import capo_codepipeline.types.tag_list

        out["tags"] = capo_codepipeline.types.tag_list._deserialize_aws_json_1_1(
            data["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreatePipelineOutput:
    out: CreatePipelineOutput = {}  # type: ignore[typeddict-item]
    if data.get("pipeline") is not None:
        import capo_codepipeline.types.pipeline_declaration

        out["pipeline"] = (
            capo_codepipeline.types.pipeline_declaration._deserialize_cbor(
                data["pipeline"]
            )
        )
    if data.get("tags") is not None:
        import capo_codepipeline.types.tag_list

        out["tags"] = capo_codepipeline.types.tag_list._deserialize_cbor(data["tags"])
    return out
