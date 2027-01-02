"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#ZonalStatisticsListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.zonal_statistics

ZonalStatisticsListInput: TypeAlias = list[
    "capo_sagemaker_geospatial.types.zonal_statistics.ZonalStatistics"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ZonalStatisticsListInput) -> list:
    return list(value)


def _deserialize_json(data: list) -> ZonalStatisticsListInput:
    return [item for item in data if item is not None]
