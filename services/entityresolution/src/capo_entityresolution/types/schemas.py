"""Generated from Smithy shape ``com.amazonaws.entityresolution#Schemas``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.schema_list

Schemas: TypeAlias = list["capo_entityresolution.types.schema_list.SchemaList"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Schemas:
    import capo_entityresolution.types.schema_list

    out: Schemas = []
    for item in data:
        if item is None:
            continue
        out.append(capo_entityresolution.types.schema_list._deserialize_json(item))
    return out
