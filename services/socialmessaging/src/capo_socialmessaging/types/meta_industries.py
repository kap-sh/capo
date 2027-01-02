"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaIndustries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.meta_industry

MetaIndustries: TypeAlias = list[
    "capo_socialmessaging.types.meta_industry.MetaIndustry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> MetaIndustries:
    return [item for item in data if item is not None]
