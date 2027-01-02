"""Generated from Smithy shape ``com.amazonaws.glue#SystemTablesConfigurationMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.configuration_key
    import capo_glue.types.configuration_value

SystemTablesConfigurationMap: TypeAlias = dict[
    "capo_glue.types.configuration_key.ConfigurationKey",
    "capo_glue.types.configuration_value.ConfigurationValue",
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(input_to_serialize: SystemTablesConfigurationMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_aws_json_1_1(data: dict) -> SystemTablesConfigurationMap:
    out: SystemTablesConfigurationMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
