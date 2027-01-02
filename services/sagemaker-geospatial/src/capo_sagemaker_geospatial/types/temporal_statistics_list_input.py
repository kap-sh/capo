"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#TemporalStatisticsListInput``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.temporal_statistics

TemporalStatisticsListInput: TypeAlias = list[
    "capo_sagemaker_geospatial.types.temporal_statistics.TemporalStatistics"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TemporalStatisticsListInput) -> list:
    return list(value)


def _deserialize_json(data: list) -> TemporalStatisticsListInput:
    return [item for item in data if item is not None]
