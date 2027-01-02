"""Generated from Smithy shape ``com.amazonaws.healthlake#DefaultProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_healthlake.types.health_lake_string

DefaultProfiles: TypeAlias = list[
    "capo_healthlake.types.health_lake_string.HealthLakeString"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DefaultProfiles) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> DefaultProfiles:
    return [item for item in data if item is not None]
