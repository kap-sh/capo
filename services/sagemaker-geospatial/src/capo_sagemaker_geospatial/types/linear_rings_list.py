"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#LinearRingsList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.linear_rings

LinearRingsList: TypeAlias = list[
    "capo_sagemaker_geospatial.types.linear_rings.LinearRings"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LinearRingsList) -> list:
    import capo_sagemaker_geospatial.types.linear_rings

    out: list = []
    for item in value:
        out.append(capo_sagemaker_geospatial.types.linear_rings._serialize_json(item))
    return out


def _deserialize_json(data: list) -> LinearRingsList:
    import capo_sagemaker_geospatial.types.linear_rings

    out: LinearRingsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_geospatial.types.linear_rings._deserialize_json(item))
    return out


def _redact_sensitive(value: LinearRingsList) -> list[Any]:
    import capo_sagemaker_geospatial.types.linear_rings

    return [
        capo_sagemaker_geospatial.types.linear_rings._redact_sensitive(item)
        for item in value
    ]
