"""Generated from Smithy shape ``com.amazonaws.configservice#RetentionConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.retention_configuration

RetentionConfigurationList: TypeAlias = list[
    "capo_config_service.types.retention_configuration.RetentionConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RetentionConfigurationList:
    import capo_config_service.types.retention_configuration

    out: RetentionConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.retention_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
