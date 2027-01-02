"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ValidationsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.field_validation_configuration

ValidationsList: TypeAlias = list[
    "capo_amplifyuibuilder.types.field_validation_configuration.FieldValidationConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ValidationsList) -> list:
    import capo_amplifyuibuilder.types.field_validation_configuration

    out: list = []
    for item in value:
        out.append(
            capo_amplifyuibuilder.types.field_validation_configuration._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> ValidationsList:
    import capo_amplifyuibuilder.types.field_validation_configuration

    out: ValidationsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_amplifyuibuilder.types.field_validation_configuration._deserialize_json(
                item
            )
        )
    return out
