"""Generated from Smithy shape ``com.amazonaws.location#SearchForPositionResultList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_location.types.search_for_position_result

SearchForPositionResultList: TypeAlias = list[
    "capo_location.types.search_for_position_result.SearchForPositionResult"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SearchForPositionResultList:
    import capo_location.types.search_for_position_result

    out: SearchForPositionResultList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_location.types.search_for_position_result._deserialize_json(item)
        )
    return out


def _redact_sensitive(value: SearchForPositionResultList) -> list[Any]:
    import capo_location.types.search_for_position_result

    return [
        capo_location.types.search_for_position_result._redact_sensitive(item)
        for item in value
    ]
