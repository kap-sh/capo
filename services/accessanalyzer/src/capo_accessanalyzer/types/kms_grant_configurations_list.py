"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#KmsGrantConfigurationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_accessanalyzer.types.kms_grant_configuration

KmsGrantConfigurationsList: TypeAlias = list[
    "capo_accessanalyzer.types.kms_grant_configuration.KmsGrantConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KmsGrantConfigurationsList) -> list:
    import capo_accessanalyzer.types.kms_grant_configuration

    out: list = []
    for item in value:
        out.append(
            capo_accessanalyzer.types.kms_grant_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> KmsGrantConfigurationsList:
    import capo_accessanalyzer.types.kms_grant_configuration

    out: KmsGrantConfigurationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_accessanalyzer.types.kms_grant_configuration._deserialize_json(item)
        )
    return out
