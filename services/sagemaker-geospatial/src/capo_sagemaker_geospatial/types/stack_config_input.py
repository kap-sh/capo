"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#StackConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.output_resolution_stack_input
    import capo_sagemaker_geospatial.types.string_list_input


class StackConfigInput(TypedDict, closed=True):
    output_resolution: NotRequired[
        "capo_sagemaker_geospatial.types.output_resolution_stack_input.OutputResolutionStackInput"
    ]
    """<p>The structure representing output resolution (in target georeferenced units) of the result of stacking operation.</p>"""
    target_bands: NotRequired[
        "capo_sagemaker_geospatial.types.string_list_input.StringListInput"
    ]
    """<p>A list of bands to be stacked in the specified order. When the parameter is not provided, all the available bands in the data collection are stacked in the alphabetical order of their asset names.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StackConfigInput) -> dict:
    out: dict = {}
    if "output_resolution" in value:
        import capo_sagemaker_geospatial.types.output_resolution_stack_input

        out["OutputResolution"] = (
            capo_sagemaker_geospatial.types.output_resolution_stack_input._serialize_json(
                value["output_resolution"]
            )
        )
    if "target_bands" in value:
        import capo_sagemaker_geospatial.types.string_list_input

        out["TargetBands"] = (
            capo_sagemaker_geospatial.types.string_list_input._serialize_json(
                value["target_bands"]
            )
        )
    return out


def _deserialize_json(data: dict) -> StackConfigInput:
    out: StackConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("OutputResolution") is not None:
        import capo_sagemaker_geospatial.types.output_resolution_stack_input

        out["output_resolution"] = (
            capo_sagemaker_geospatial.types.output_resolution_stack_input._deserialize_json(
                data["OutputResolution"]
            )
        )
    if data.get("TargetBands") is not None:
        import capo_sagemaker_geospatial.types.string_list_input

        out["target_bands"] = (
            capo_sagemaker_geospatial.types.string_list_input._deserialize_json(
                data["TargetBands"]
            )
        )
    return out
