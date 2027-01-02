"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#RasterDataCollectionQueryOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

from capo_sagemaker_geospatial.errors import DeserializationError

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.area_of_interest
    import capo_sagemaker_geospatial.types.data_collection_arn
    import capo_sagemaker_geospatial.types.property_filters
    import capo_sagemaker_geospatial.types.time_range_filter_output


class RasterDataCollectionQueryOutput(TypedDict, closed=True):
    raster_data_collection_arn: (
        "capo_sagemaker_geospatial.types.data_collection_arn.DataCollectionArn"
    )
    """<p>The ARN of the Raster Data Collection against which the search is done.</p>"""
    raster_data_collection_name: "str"
    """<p>The name of the raster data collection.</p>"""
    time_range_filter: (
        "capo_sagemaker_geospatial.types.time_range_filter_output.TimeRangeFilterOutput"
    )
    """<p>The TimeRange filter used in the search.</p>"""
    area_of_interest: NotRequired[
        "capo_sagemaker_geospatial.types.area_of_interest.AreaOfInterest"
    ]
    """<p>The Area of Interest used in the search.</p>"""
    property_filters: NotRequired[
        "capo_sagemaker_geospatial.types.property_filters.PropertyFilters"
    ]
    """<p>Property filters used in the search.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RasterDataCollectionQueryOutput:
    out: RasterDataCollectionQueryOutput = {}  # type: ignore[typeddict-item]
    if data.get("RasterDataCollectionArn") is not None:
        out["raster_data_collection_arn"] = data["RasterDataCollectionArn"]
    else:
        out["raster_data_collection_arn"] = ""
    if data.get("RasterDataCollectionName") is not None:
        out["raster_data_collection_name"] = data["RasterDataCollectionName"]
    else:
        out["raster_data_collection_name"] = ""
    if data.get("TimeRangeFilter") is not None:
        import capo_sagemaker_geospatial.types.time_range_filter_output

        out["time_range_filter"] = (
            capo_sagemaker_geospatial.types.time_range_filter_output._deserialize_json(
                data["TimeRangeFilter"]
            )
        )
    else:
        raise DeserializationError(
            "RasterDataCollectionQueryOutput.time_range_filter required"
        )
    if data.get("AreaOfInterest") is not None:
        import capo_sagemaker_geospatial.types.area_of_interest

        out["area_of_interest"] = (
            capo_sagemaker_geospatial.types.area_of_interest._deserialize_json(
                data["AreaOfInterest"]
            )
        )
    if data.get("PropertyFilters") is not None:
        import capo_sagemaker_geospatial.types.property_filters

        out["property_filters"] = (
            capo_sagemaker_geospatial.types.property_filters._deserialize_json(
                data["PropertyFilters"]
            )
        )
    return out


def _redact_sensitive(value: RasterDataCollectionQueryOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "time_range_filter" in value:
        out["time_range_filter"] = "*** Sensitive Data Redacted ***"
    if "area_of_interest" in value:
        import capo_sagemaker_geospatial.types.area_of_interest

        out["area_of_interest"] = (
            capo_sagemaker_geospatial.types.area_of_interest._redact_sensitive(
                value["area_of_interest"]
            )
        )
    return out
