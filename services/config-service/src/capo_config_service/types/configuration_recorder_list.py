"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigurationRecorderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.configuration_recorder

ConfigurationRecorderList: TypeAlias = list[
    "capo_config_service.types.configuration_recorder.ConfigurationRecorder"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationRecorderList:
    import capo_config_service.types.configuration_recorder

    out: ConfigurationRecorderList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.configuration_recorder._deserialize_aws_json_1_1(
                item
            )
        )
    return out
