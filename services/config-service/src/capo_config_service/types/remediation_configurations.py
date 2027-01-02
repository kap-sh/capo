"""Generated from Smithy shape ``com.amazonaws.configservice#RemediationConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.remediation_configuration

RemediationConfigurations: TypeAlias = list[
    "capo_config_service.types.remediation_configuration.RemediationConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RemediationConfigurations) -> list:
    import capo_config_service.types.remediation_configuration

    out: list = []
    for item in value:
        out.append(
            capo_config_service.types.remediation_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> RemediationConfigurations:
    import capo_config_service.types.remediation_configuration

    out: RemediationConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.remediation_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
