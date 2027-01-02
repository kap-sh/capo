"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#FilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.filter

FilterList: TypeAlias = list["capo_sagemaker_geospatial.types.filter.Filter"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FilterList:
    import capo_sagemaker_geospatial.types.filter

    out: FilterList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_geospatial.types.filter._deserialize_json(item))
    return out
