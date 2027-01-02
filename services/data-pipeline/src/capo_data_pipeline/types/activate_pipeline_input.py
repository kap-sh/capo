"""Generated from Smithy shape ``com.amazonaws.datapipeline#ActivatePipelineInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.id
    import capo_data_pipeline.types.parameter_value_list
    import capo_data_pipeline.types.timestamp


class ActivatePipelineInput(TypedDict, closed=True):
    pipeline_id: "capo_data_pipeline.types.id.id"
    """<p>The ID of the pipeline.</p>"""
    parameter_values: NotRequired[
        "capo_data_pipeline.types.parameter_value_list.ParameterValueList"
    ]
    """<p>A list of parameter values to pass to the pipeline at activation.</p>"""
    start_timestamp: NotRequired["capo_data_pipeline.types.timestamp.timestamp"]
    """<p>The date and time to resume the pipeline. By default, the pipeline resumes from the last completed execution.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ActivatePipelineInput) -> dict:
    out: dict = {}
    out["pipelineId"] = value["pipeline_id"]
    if "parameter_values" in value:
        import capo_data_pipeline.types.parameter_value_list

        out["parameterValues"] = (
            capo_data_pipeline.types.parameter_value_list._serialize_aws_json_1_1(
                value["parameter_values"]
            )
        )
    if "start_timestamp" in value:
        import capo_data_pipeline.types.timestamp

        out["startTimestamp"] = (
            capo_data_pipeline.types.timestamp._serialize_aws_json_1_1(
                value["start_timestamp"]
            )
        )
    return out
