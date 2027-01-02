"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#EarthObservationJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.list_earth_observation_job_output_config

EarthObservationJobList: TypeAlias = list[
    "capo_sagemaker_geospatial.types.list_earth_observation_job_output_config.ListEarthObservationJobOutputConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EarthObservationJobList:
    import capo_sagemaker_geospatial.types.list_earth_observation_job_output_config

    out: EarthObservationJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_geospatial.types.list_earth_observation_job_output_config._deserialize_json(
                item
            )
        )
    return out
