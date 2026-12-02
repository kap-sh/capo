"""Generated from Smithy shape ``com.amazonaws.amplifygen3#IntegrationEnvironmentVariableDescriptorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_environment_variable_descriptor

IntegrationEnvironmentVariableDescriptorList: TypeAlias = list[
    "capo_amplifygen3.types.integration_environment_variable_descriptor.IntegrationEnvironmentVariableDescriptor"
]


# --- restJson1 ser/de ---
def serialize_json(value: IntegrationEnvironmentVariableDescriptorList) -> list:
    import capo_amplifygen3.types.integration_environment_variable_descriptor

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.integration_environment_variable_descriptor.serialize_json(
                item
            )
        )
    return out


def deserialize_json(data: list) -> IntegrationEnvironmentVariableDescriptorList:
    import capo_amplifygen3.types.integration_environment_variable_descriptor

    out: IntegrationEnvironmentVariableDescriptorList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifygen3.types.integration_environment_variable_descriptor.deserialize_json(
                item
            )
        )
    return out
