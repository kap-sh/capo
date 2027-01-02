"""Generated from Smithy shape ``com.amazonaws.cleanrooms#InheritedAllowedResultReceiversSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_cleanrooms.types.inherited_allowed_result_receivers_source

InheritedAllowedResultReceiversSourceList: TypeAlias = list[
    "capo_cleanrooms.types.inherited_allowed_result_receivers_source.InheritedAllowedResultReceiversSource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> InheritedAllowedResultReceiversSourceList:
    import capo_cleanrooms.types.inherited_allowed_result_receivers_source

    out: InheritedAllowedResultReceiversSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_cleanrooms.types.inherited_allowed_result_receivers_source._deserialize_json(
                item
            )
        )
    return out
