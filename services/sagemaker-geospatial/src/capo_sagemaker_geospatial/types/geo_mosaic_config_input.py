"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#GeoMosaicConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.algorithm_name_geo_mosaic
    import capo_sagemaker_geospatial.types.string_list_input


class GeoMosaicConfigInput(TypedDict, closed=True):
    algorithm_name: NotRequired[
        "capo_sagemaker_geospatial.types.algorithm_name_geo_mosaic.AlgorithmNameGeoMosaic"
    ]
    """<p>The name of the algorithm being used for geomosaic.</p>"""
    target_bands: NotRequired[
        "capo_sagemaker_geospatial.types.string_list_input.StringListInput"
    ]
    """<p>The target bands for geomosaic.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GeoMosaicConfigInput) -> dict:
    out: dict = {}
    if "algorithm_name" in value:
        out["AlgorithmName"] = value["algorithm_name"]
    if "target_bands" in value:
        import capo_sagemaker_geospatial.types.string_list_input

        out["TargetBands"] = (
            capo_sagemaker_geospatial.types.string_list_input._serialize_json(
                value["target_bands"]
            )
        )
    return out


def _deserialize_json(data: dict) -> GeoMosaicConfigInput:
    out: GeoMosaicConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("AlgorithmName") is not None:
        out["algorithm_name"] = data["AlgorithmName"]
    if data.get("TargetBands") is not None:
        import capo_sagemaker_geospatial.types.string_list_input

        out["target_bands"] = (
            capo_sagemaker_geospatial.types.string_list_input._deserialize_json(
                data["TargetBands"]
            )
        )
    return out
