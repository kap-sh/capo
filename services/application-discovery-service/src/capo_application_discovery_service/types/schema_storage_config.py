"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#SchemaStorageConfig``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.database_name
    import capo_application_discovery_service.types.string

SchemaStorageConfig: TypeAlias = dict[
    "capo_application_discovery_service.types.database_name.DatabaseName",
    "capo_application_discovery_service.types.string.String",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SchemaStorageConfig:
    out: SchemaStorageConfig = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
