"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#RasterDataCollectionQueryWithBandFilterInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.area_of_interest
    import capo_sagemaker_geospatial.types.property_filters
    import capo_sagemaker_geospatial.types.string_list_input
    import capo_sagemaker_geospatial.types.time_range_filter_input


class RasterDataCollectionQueryWithBandFilterInput(TypedDict, closed=True):
    time_range_filter: (
        "capo_sagemaker_geospatial.types.time_range_filter_input.TimeRangeFilterInput"
    )
    """<p>The TimeRange Filter used in the search query.</p>"""
    area_of_interest: NotRequired[
        "capo_sagemaker_geospatial.types.area_of_interest.AreaOfInterest"
    ]
    """<p>The Area of interest to be used in the search query.</p>"""
    property_filters: NotRequired[
        "capo_sagemaker_geospatial.types.property_filters.PropertyFilters"
    ]
    """<p>The Property Filters used in the search query.</p>"""
    band_filter: NotRequired[
        "capo_sagemaker_geospatial.types.string_list_input.StringListInput"
    ]
    """<p>The list of Bands to be displayed in the result for each item.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RasterDataCollectionQueryWithBandFilterInput) -> dict:
    out: dict = {}
    import capo_sagemaker_geospatial.types.time_range_filter_input

    out["TimeRangeFilter"] = (
        capo_sagemaker_geospatial.types.time_range_filter_input._serialize_json(
            value["time_range_filter"]
        )
    )
    if "area_of_interest" in value:
        import capo_sagemaker_geospatial.types.area_of_interest

        out["AreaOfInterest"] = (
            capo_sagemaker_geospatial.types.area_of_interest._serialize_json(
                value["area_of_interest"]
            )
        )
    if "property_filters" in value:
        import capo_sagemaker_geospatial.types.property_filters

        out["PropertyFilters"] = (
            capo_sagemaker_geospatial.types.property_filters._serialize_json(
                value["property_filters"]
            )
        )
    if "band_filter" in value:
        import capo_sagemaker_geospatial.types.string_list_input

        out["BandFilter"] = (
            capo_sagemaker_geospatial.types.string_list_input._serialize_json(
                value["band_filter"]
            )
        )
    return out


def _redact_sensitive(
    value: RasterDataCollectionQueryWithBandFilterInput,
) -> dict[str, Any]:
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
