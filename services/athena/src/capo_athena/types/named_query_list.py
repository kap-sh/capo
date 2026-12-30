"""Generated from Smithy shape ``com.amazonaws.athena#NamedQueryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_athena.types.named_query

NamedQueryList: TypeAlias = list["capo_athena.types.named_query.NamedQuery"]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> NamedQueryList:
    import capo_athena.types.named_query

    out: NamedQueryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_athena.types.named_query.deserialize_json(item))
    return out
