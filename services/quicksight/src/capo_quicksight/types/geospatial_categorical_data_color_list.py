"""Generated from Smithy shape ``com.amazonaws.quicksight#GeospatialCategoricalDataColorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.geospatial_categorical_data_color

GeospatialCategoricalDataColorList: TypeAlias = list[
    "capo_quicksight.types.geospatial_categorical_data_color.GeospatialCategoricalDataColor"
]


# --- restJson1 ser/de ---
def _serialize_json(value: GeospatialCategoricalDataColorList) -> list:
    import capo_quicksight.types.geospatial_categorical_data_color

    out: list = []
    for item in value:
        out.append(
            capo_quicksight.types.geospatial_categorical_data_color._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> GeospatialCategoricalDataColorList:
    import capo_quicksight.types.geospatial_categorical_data_color

    out: GeospatialCategoricalDataColorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.geospatial_categorical_data_color._deserialize_json(
                item
            )
        )
    return out
