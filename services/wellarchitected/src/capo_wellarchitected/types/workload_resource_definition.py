"""Generated from Smithy shape ``com.amazonaws.wellarchitected#WorkloadResourceDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.definition_type

WorkloadResourceDefinition: TypeAlias = list[
    "capo_wellarchitected.types.definition_type.DefinitionType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: WorkloadResourceDefinition) -> list:
    import capo_wellarchitected.types.definition_type

    out: list = []
    for item in value:
        out.append(capo_wellarchitected.types.definition_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> WorkloadResourceDefinition:
    import capo_wellarchitected.types.definition_type

    out: WorkloadResourceDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(capo_wellarchitected.types.definition_type._deserialize_json(item))
    return out
