"""Generated from Smithy shape ``com.amazonaws.codepipeline#PipelineExecutionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.succeeded_in_stage_filter


class PipelineExecutionFilter(TypedDict, closed=True):
    succeeded_in_stage: NotRequired[
        "capo_codepipeline.types.succeeded_in_stage_filter.SucceededInStageFilter"
    ]
    """<p>Filter for pipeline executions where the stage was successful in the current pipeline version.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PipelineExecutionFilter) -> dict:
    out: dict = {}
    if "succeeded_in_stage" in value:
        import capo_codepipeline.types.succeeded_in_stage_filter

        out["succeededInStage"] = (
            capo_codepipeline.types.succeeded_in_stage_filter._serialize_aws_json_1_1(
                value["succeeded_in_stage"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: PipelineExecutionFilter) -> dict:
    out: dict = {}
    if "succeeded_in_stage" in value:
        import capo_codepipeline.types.succeeded_in_stage_filter

        out["succeededInStage"] = (
            capo_codepipeline.types.succeeded_in_stage_filter._serialize_cbor(
                value["succeeded_in_stage"]
            )
        )
    return out
