"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#CloudRemovalConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.algorithm_name_cloud_removal
    import capo_sagemaker_geospatial.types.string_list_input


class CloudRemovalConfigInput(TypedDict, closed=True):
    algorithm_name: NotRequired[
        "capo_sagemaker_geospatial.types.algorithm_name_cloud_removal.AlgorithmNameCloudRemoval"
    ]
    """<p>The name of the algorithm used for cloud removal.</p>"""
    interpolation_value: NotRequired["str"]
    """<p>The interpolation value you provide for cloud removal.</p>"""
    target_bands: NotRequired[
        "capo_sagemaker_geospatial.types.string_list_input.StringListInput"
    ]
    """<p>TargetBands to be returned in the output of CloudRemoval operation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CloudRemovalConfigInput) -> dict:
    out: dict = {}
    if "algorithm_name" in value:
        out["AlgorithmName"] = value["algorithm_name"]
    if "interpolation_value" in value:
        out["InterpolationValue"] = value["interpolation_value"]
    if "target_bands" in value:
        import capo_sagemaker_geospatial.types.string_list_input

        out["TargetBands"] = (
            capo_sagemaker_geospatial.types.string_list_input._serialize_json(
                value["target_bands"]
            )
        )
    return out


def _deserialize_json(data: dict) -> CloudRemovalConfigInput:
    out: CloudRemovalConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmName") is not None:
        out["algorithm_name"] = data["AlgorithmName"]
    if data.get("InterpolationValue") is not None:
        out["interpolation_value"] = data["InterpolationValue"]
    if data.get("TargetBands") is not None:
        import capo_sagemaker_geospatial.types.string_list_input

        out["target_bands"] = (
            capo_sagemaker_geospatial.types.string_list_input._deserialize_json(
                data["TargetBands"]
            )
        )
    return out
