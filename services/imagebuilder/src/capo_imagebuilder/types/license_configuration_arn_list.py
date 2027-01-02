"""Generated from Smithy shape ``com.amazonaws.imagebuilder#LicenseConfigurationArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.license_configuration_arn

LicenseConfigurationArnList: TypeAlias = list[
    "capo_imagebuilder.types.license_configuration_arn.LicenseConfigurationArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: LicenseConfigurationArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> LicenseConfigurationArnList:
    return [item for item in data if item is not None]
