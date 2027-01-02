"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfSearchResourcesCriteria``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.search_resources_criteria

__listOfSearchResourcesCriteria: TypeAlias = list[
    "capo_macie2.types.search_resources_criteria.SearchResourcesCriteria"
]


# --- restJson1 ser/de ---
def _serialize_json(value: __listOfSearchResourcesCriteria) -> list:
    import capo_macie2.types.search_resources_criteria

    out: list = []
    for item in value:
        out.append(capo_macie2.types.search_resources_criteria._serialize_json(item))
    return out
