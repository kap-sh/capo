"""Generated from Smithy shape ``com.amazonaws.sagemakeredge#Definitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_edge.types.definition

Definitions: TypeAlias = list["capo_sagemaker_edge.types.definition.Definition"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Definitions:
    import capo_sagemaker_edge.types.definition

    out: Definitions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker_edge.types.definition._deserialize_json(item))
    return out
