"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ConfigurationTagSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration_tag

ConfigurationTagSet: TypeAlias = list[
    "capo_application_discovery_service.types.configuration_tag.ConfigurationTag"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ConfigurationTagSet:
    import capo_application_discovery_service.types.configuration_tag

    out: ConfigurationTagSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_discovery_service.types.configuration_tag._deserialize_aws_json_1_1(
                item
            )
        )
    return out
