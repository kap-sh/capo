"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#SearchRasterDataCollectionInput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.data_collection_arn
    import capo_sagemaker_geospatial.types.next_token
    import capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input


class SearchRasterDataCollectionInput(TypedDict, closed=True):
    arn: "capo_sagemaker_geospatial.types.data_collection_arn.DataCollectionArn"
    """<p>The Amazon Resource Name (ARN) of the raster data collection.</p>"""
    raster_data_collection_query: "capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input.RasterDataCollectionQueryWithBandFilterInput"
    """<p>RasterDataCollectionQuery consisting of <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_AreaOfInterest.html">AreaOfInterest(AOI)</a>, <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_PropertyFilter.html">PropertyFilters</a> and <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_TimeRangeFilterInput.html">TimeRangeFilterInput</a> used in <a href="https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_geospatial_SearchRasterDataCollection.html">SearchRasterDataCollection</a>.</p>"""
    next_token: NotRequired["capo_sagemaker_geospatial.types.next_token.NextToken"]
    """<p>If the previous response was truncated, you receive this token. Use it in your next request to receive the next set of results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchRasterDataCollectionInput) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    import capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input

    out["RasterDataCollectionQuery"] = (
        capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input._serialize_json(
            value["raster_data_collection_query"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def _redact_sensitive(value: SearchRasterDataCollectionInput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "raster_data_collection_query" in value:
        import capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input

        out["raster_data_collection_query"] = (
            capo_sagemaker_geospatial.types.raster_data_collection_query_with_band_filter_input._redact_sensitive(
                value["raster_data_collection_query"]
            )
        )
    if "next_token" in value:
        out["next_token"] = "*** Sensitive Data Redacted ***"
    return out
