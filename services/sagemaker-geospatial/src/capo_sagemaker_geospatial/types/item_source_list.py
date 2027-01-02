"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#ItemSourceList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.item_source

ItemSourceList: TypeAlias = list[
    "capo_sagemaker_geospatial.types.item_source.ItemSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ItemSourceList:
    import capo_sagemaker_geospatial.types.item_source

    out: ItemSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_geospatial.types.item_source._deserialize_json(item))
    return out


def _redact_sensitive(value: ItemSourceList) -> list[Any]:
    import capo_sagemaker_geospatial.types.item_source

    return [
        capo_sagemaker_geospatial.types.item_source._redact_sensitive(item)
        for item in value
    ]
