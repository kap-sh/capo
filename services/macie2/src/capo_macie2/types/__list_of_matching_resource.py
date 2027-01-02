"""Generated from Smithy shape ``com.amazonaws.macie2#__listOfMatchingResource``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_macie2.types.matching_resource

__listOfMatchingResource: TypeAlias = list[
    "capo_macie2.types.matching_resource.MatchingResource"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfMatchingResource:
    import capo_macie2.types.matching_resource

    out: __listOfMatchingResource = []
    for item in data:
        if item is None:
            continue
        out.append(capo_macie2.types.matching_resource._deserialize_json(item))
    return out
