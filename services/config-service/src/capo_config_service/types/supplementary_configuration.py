"""Generated from Smithy shape ``com.amazonaws.configservice#SupplementaryConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.supplementary_configuration_name
    import capo_config_service.types.supplementary_configuration_value

SupplementaryConfiguration: TypeAlias = dict[
    "capo_config_service.types.supplementary_configuration_name.SupplementaryConfigurationName",
    "capo_config_service.types.supplementary_configuration_value.SupplementaryConfigurationValue",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SupplementaryConfiguration:
    out: SupplementaryConfiguration = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
