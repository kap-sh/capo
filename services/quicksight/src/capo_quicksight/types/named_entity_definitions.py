"""Generated from Smithy shape ``com.amazonaws.quicksight#NamedEntityDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.named_entity_definition

NamedEntityDefinitions: TypeAlias = list[
    "capo_quicksight.types.named_entity_definition.NamedEntityDefinition"
]


# --- restJson1 ser/de ---
def _serialize_json(value: NamedEntityDefinitions) -> list:
    import capo_quicksight.types.named_entity_definition

    out: list = []
    for item in value:
        out.append(capo_quicksight.types.named_entity_definition._serialize_json(item))
    return out


def _deserialize_json(data: list) -> NamedEntityDefinitions:
    import capo_quicksight.types.named_entity_definition

    out: NamedEntityDefinitions = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_quicksight.types.named_entity_definition._deserialize_json(item)
        )
    return out
