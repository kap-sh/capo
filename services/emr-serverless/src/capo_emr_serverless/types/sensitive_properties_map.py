"""Generated from Smithy shape ``com.amazonaws.emrserverless#SensitivePropertiesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr_serverless.types.configuration_property_key
    import capo_emr_serverless.types.configuration_property_value

SensitivePropertiesMap: TypeAlias = dict[
    "capo_emr_serverless.types.configuration_property_key.ConfigurationPropertyKey",
    "capo_emr_serverless.types.configuration_property_value.ConfigurationPropertyValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SensitivePropertiesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out


def _deserialize_json(data: dict) -> SensitivePropertiesMap:
    out: SensitivePropertiesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
