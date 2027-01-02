"""Generated from Smithy shape ``com.amazonaws.datazone#EnvironmentConfigurationUserParametersList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.environment_configuration_user_parameter

EnvironmentConfigurationUserParametersList: TypeAlias = list[
    "capo_datazone.types.environment_configuration_user_parameter.EnvironmentConfigurationUserParameter"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EnvironmentConfigurationUserParametersList) -> list:
    import capo_datazone.types.environment_configuration_user_parameter

    out: list = []
    for item in value:
        out.append(
            capo_datazone.types.environment_configuration_user_parameter._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> EnvironmentConfigurationUserParametersList:
    import capo_datazone.types.environment_configuration_user_parameter

    out: EnvironmentConfigurationUserParametersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_datazone.types.environment_configuration_user_parameter._deserialize_json(
                item
            )
        )
    return out


def _redact_sensitive(value: EnvironmentConfigurationUserParametersList) -> list[Any]:
    import capo_datazone.types.environment_configuration_user_parameter

    return [
        capo_datazone.types.environment_configuration_user_parameter._redact_sensitive(
            item
        )
        for item in value
    ]
