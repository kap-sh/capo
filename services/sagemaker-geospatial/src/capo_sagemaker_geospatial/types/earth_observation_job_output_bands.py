"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#EarthObservationJobOutputBands``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.output_band

EarthObservationJobOutputBands: TypeAlias = list[
    "capo_sagemaker_geospatial.types.output_band.OutputBand"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EarthObservationJobOutputBands:
    import capo_sagemaker_geospatial.types.output_band

    out: EarthObservationJobOutputBands = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_geospatial.types.output_band._deserialize_json(item))
    return out
