"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#DataCollectionsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.raster_data_collection_metadata

DataCollectionsList: TypeAlias = list[
    "capo_sagemaker_geospatial.types.raster_data_collection_metadata.RasterDataCollectionMetadata"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> DataCollectionsList:
    import capo_sagemaker_geospatial.types.raster_data_collection_metadata

    out: DataCollectionsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_geospatial.types.raster_data_collection_metadata._deserialize_json(
                item
            )
        )
    return out
