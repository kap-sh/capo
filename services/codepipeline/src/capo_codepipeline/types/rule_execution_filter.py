"""Generated from Smithy shape ``com.amazonaws.codepipeline#RuleExecutionFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.latest_in_pipeline_execution_filter
    import capo_codepipeline.types.pipeline_execution_id


class RuleExecutionFilter(TypedDict, closed=True):
    pipeline_execution_id: NotRequired[
        "capo_codepipeline.types.pipeline_execution_id.PipelineExecutionId"
    ]
    """<p>The pipeline execution ID used to filter rule execution history.</p>"""
    latest_in_pipeline_execution: NotRequired[
        "capo_codepipeline.types.latest_in_pipeline_execution_filter.LatestInPipelineExecutionFilter"
    ]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RuleExecutionFilter) -> dict:
    out: dict = {}
    if "pipeline_execution_id" in value:
        out["pipelineExecutionId"] = value["pipeline_execution_id"]
    if "latest_in_pipeline_execution" in value:
        import capo_codepipeline.types.latest_in_pipeline_execution_filter

        out["latestInPipelineExecution"] = (
            capo_codepipeline.types.latest_in_pipeline_execution_filter._serialize_aws_json_1_1(
                value["latest_in_pipeline_execution"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: RuleExecutionFilter) -> dict:
    out: dict = {}
    if "pipeline_execution_id" in value:
        out["pipelineExecutionId"] = value["pipeline_execution_id"]
    if "latest_in_pipeline_execution" in value:
        import capo_codepipeline.types.latest_in_pipeline_execution_filter

        out["latestInPipelineExecution"] = (
            capo_codepipeline.types.latest_in_pipeline_execution_filter._serialize_cbor(
                value["latest_in_pipeline_execution"]
            )
        )
    return out
