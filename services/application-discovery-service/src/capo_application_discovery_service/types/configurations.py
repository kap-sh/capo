"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#Configurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration

Configurations: TypeAlias = list[
    "capo_application_discovery_service.types.configuration.Configuration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Configurations:
    import capo_application_discovery_service.types.configuration

    out: Configurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out
