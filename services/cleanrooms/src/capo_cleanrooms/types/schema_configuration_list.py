"""Generated from Smithy shape ``com.amazonaws.cleanrooms#SchemaConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.schema_configuration

SchemaConfigurationList: TypeAlias = list[
    "capo_cleanrooms.types.schema_configuration.SchemaConfiguration"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SchemaConfigurationList:
    import capo_cleanrooms.types.schema_configuration

    out: SchemaConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_cleanrooms.types.schema_configuration._deserialize_json(item))
    return out
