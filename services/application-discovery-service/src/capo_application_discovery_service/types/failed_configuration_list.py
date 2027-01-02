"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#FailedConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.failed_configuration

FailedConfigurationList: TypeAlias = list[
    "capo_application_discovery_service.types.failed_configuration.FailedConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedConfigurationList:
    import capo_application_discovery_service.types.failed_configuration

    out: FailedConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.failed_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
