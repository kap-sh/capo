"""Generated from Smithy shape ``com.amazonaws.quicksight#Namespaces``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.namespace_info_v2

Namespaces: TypeAlias = list["capo_quicksight.types.namespace_info_v2.NamespaceInfoV2"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> Namespaces:
    import capo_quicksight.types.namespace_info_v2

    out: Namespaces = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.namespace_info_v2._deserialize_json(item))
    return out
