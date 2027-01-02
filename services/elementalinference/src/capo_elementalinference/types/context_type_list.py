"""Generated from Smithy shape ``com.amazonaws.elementalinference#ContextTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_elementalinference.types.context_type

ContextTypeList: TypeAlias = list[
    "capo_elementalinference.types.context_type.ContextType"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ContextTypeList:
    import capo_elementalinference.types.context_type

    out: ContextTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_elementalinference.types.context_type._deserialize_json(item))
    return out
