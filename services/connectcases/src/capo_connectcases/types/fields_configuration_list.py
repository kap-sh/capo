"""Generated from Smithy shape ``com.amazonaws.connectcases#FieldsConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connectcases.types.fields_configuration

FieldsConfigurationList: TypeAlias = list[
    "capo_connectcases.types.fields_configuration.FieldsConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: FieldsConfigurationList) -> list:
    import capo_connectcases.types.fields_configuration

    out: list = []
    for item in value:
        out.append(capo_connectcases.types.fields_configuration._serialize_json(item))
    return out
