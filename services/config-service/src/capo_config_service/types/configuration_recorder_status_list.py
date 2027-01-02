"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationRecorderStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder_status

ConfigurationRecorderStatusList: TypeAlias = list[
    "capo_config_service.types.configuration_recorder_status.ConfigurationRecorderStatus"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationRecorderStatusList:
    import capo_config_service.types.configuration_recorder_status

    out: ConfigurationRecorderStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.configuration_recorder_status._deserialize_aws_json_1_1(
                item
            )
        )
    return out
