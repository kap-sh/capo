"""Generated from Smithy shape ``com.amazonaws.entityresolution#ProviderSchemaAttributes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_entityresolution.types.provider_schema_attribute

ProviderSchemaAttributes: TypeAlias = list[
    "capo_entityresolution.types.provider_schema_attribute.ProviderSchemaAttribute"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ProviderSchemaAttributes:
    import capo_entityresolution.types.provider_schema_attribute

    out: ProviderSchemaAttributes = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_entityresolution.types.provider_schema_attribute._deserialize_json(
                item
            )
        )
    return out
