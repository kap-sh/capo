"""Generated from Smithy shape ``com.amazonaws.datapipeline#GetPipelineDefinitionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_data_pipeline.types.parameter_object_list
    import capo_data_pipeline.types.parameter_value_list
    import capo_data_pipeline.types.pipeline_object_list


class GetPipelineDefinitionOutput(TypedDict, closed=True):
    pipeline_objects: NotRequired[
        "capo_data_pipeline.types.pipeline_object_list.PipelineObjectList"
    ]
    """<p>The objects defined in the pipeline.</p>"""
    parameter_objects: NotRequired[
        "capo_data_pipeline.types.parameter_object_list.ParameterObjectList"
    ]
    """<p>The parameter objects used in the pipeline definition.</p>"""
    parameter_values: NotRequired[
        "capo_data_pipeline.types.parameter_value_list.ParameterValueList"
    ]
    """<p>The parameter values used in the pipeline definition.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPipelineDefinitionOutput:
    out: GetPipelineDefinitionOutput = {}  # type: ignore[typeddict-item]
    if data.get("pipelineObjects") is not None:
        import capo_data_pipeline.types.pipeline_object_list

        out["pipeline_objects"] = (
            capo_data_pipeline.types.pipeline_object_list._deserialize_aws_json_1_1(
                data["pipelineObjects"]
            )
        )
    if data.get("parameterObjects") is not None:
        import capo_data_pipeline.types.parameter_object_list

        out["parameter_objects"] = (
            capo_data_pipeline.types.parameter_object_list._deserialize_aws_json_1_1(
                data["parameterObjects"]
            )
        )
    if data.get("parameterValues") is not None:
        import capo_data_pipeline.types.parameter_value_list

        out["parameter_values"] = (
            capo_data_pipeline.types.parameter_value_list._deserialize_aws_json_1_1(
                data["parameterValues"]
            )
        )
    return out
