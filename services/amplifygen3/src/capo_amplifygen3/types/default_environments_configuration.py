"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DefaultEnvironmentsConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.default_environment_configuration

DefaultEnvironmentsConfiguration: TypeAlias = list[
    "capo_amplifygen3.types.default_environment_configuration.DefaultEnvironmentConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: DefaultEnvironmentsConfiguration) -> list:
    import capo_amplifygen3.types.default_environment_configuration

    out: list = []
    for item in value:
        out.append(
            capo_amplifygen3.types.default_environment_configuration._serialize_json(
                item
            )
        )
    return out
