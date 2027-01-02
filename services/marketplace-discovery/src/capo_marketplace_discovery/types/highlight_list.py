"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#HighlightList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.non_empty_string

HighlightList: TypeAlias = list[
    "capo_marketplace_discovery.types.non_empty_string.NonEmptyString"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HighlightList:
    return [item for item in data if item is not None]
