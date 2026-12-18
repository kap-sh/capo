"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#GetTileInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.earth_observation_job_arn
    import capo_sagemaker_geospatial.types.execution_role_arn
    import capo_sagemaker_geospatial.types.output_type
    import capo_sagemaker_geospatial.types.string_list_input
    import capo_sagemaker_geospatial.types.target_options


class GetTileInput(TypedDict, closed=True):
    x: "int"
    """<p>The x coordinate of the tile input.</p>"""
    y: "int"
    """<p>The y coordinate of the tile input.</p>"""
    z: "int"
    """<p>The z coordinate of the tile input.</p>"""
    image_assets: "capo_sagemaker_geospatial.types.string_list_input.StringListInput"
    """<p>The particular assets or bands to tile.</p>"""
    target: "capo_sagemaker_geospatial.types.target_options.TargetOptions"
    """<p>Determines what part of the Earth Observation job to tile. 'INPUT' or 'OUTPUT' are the valid options.</p>"""
    arn: "capo_sagemaker_geospatial.types.earth_observation_job_arn.EarthObservationJobArn"
    """<p>The Amazon Resource Name (ARN) of the tile operation.</p>"""
    image_mask: NotRequired["bool"]
    """<p>Determines whether or not to return a valid data mask.</p>"""
    output_format: NotRequired["str"]
    """<p>The data format of the output tile. The formats include .npy, .png and .jpg.</p>"""
    time_range_filter: NotRequired["str"]
    """<p>Time range filter applied to imagery to find the images to tile.</p>"""
    property_filters: NotRequired["str"]
    """<p>Property filters for the imagery to tile.</p>"""
    output_data_type: NotRequired[
        "capo_sagemaker_geospatial.types.output_type.OutputType"
    ]
    """<p>The output data type of the tile operation.</p>"""
    execution_role_arn: NotRequired[
        "capo_sagemaker_geospatial.types.execution_role_arn.ExecutionRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role that you specify.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTileInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTileInput:
    out: GetTileInput = {}  # type: ignore[typeddict-item]
    if data.get("x") is not None:
        out["x"] = data["x"]
    else:
        out["x"] = 0
    if data.get("y") is not None:
        out["y"] = data["y"]
    else:
        out["y"] = 0
    if data.get("z") is not None:
        out["z"] = data["z"]
    else:
        out["z"] = 0
    if data.get("ImageAssets") is not None:
        import capo_sagemaker_geospatial.types.string_list_input

        out["image_assets"] = (
            capo_sagemaker_geospatial.types.string_list_input.deserialize_json(
                data["ImageAssets"]
            )
        )
    else:
        out["image_assets"] = []
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    else:
        out["target"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("ImageMask") is not None:
        out["image_mask"] = data["ImageMask"]
    if data.get("OutputFormat") is not None:
        out["output_format"] = data["OutputFormat"]
    if data.get("TimeRangeFilter") is not None:
        out["time_range_filter"] = data["TimeRangeFilter"]
    if data.get("PropertyFilters") is not None:
        out["property_filters"] = data["PropertyFilters"]
    if data.get("OutputDataType") is not None:
        out["output_data_type"] = data["OutputDataType"]
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    return out
