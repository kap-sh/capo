"""Generated from Smithy shape ``com.amazonaws.codepipeline#UpdatePipelineInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.pipeline_declaration


class UpdatePipelineInput(TypedDict, closed=True):
    pipeline: "capo_codepipeline.types.pipeline_declaration.PipelineDeclaration"
    """<p>The name of the pipeline to be updated.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdatePipelineInput) -> dict:
    out: dict = {}
    import capo_codepipeline.types.pipeline_declaration

    out["pipeline"] = (
        capo_codepipeline.types.pipeline_declaration._serialize_aws_json_1_1(
            value["pipeline"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdatePipelineInput) -> dict:
    out: dict = {}
    import capo_codepipeline.types.pipeline_declaration

    out["pipeline"] = capo_codepipeline.types.pipeline_declaration._serialize_cbor(
        value["pipeline"]
    )
    return out
