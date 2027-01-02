"""Generated from Smithy shape ``com.amazonaws.imagebuilder#MarketplaceResourceType``."""

from typing import Literal, TypeAlias

MarketplaceResourceType: TypeAlias = Literal[
    "COMPONENT_DATA",
    "COMPONENT_ARTIFACT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: MarketplaceResourceType) -> str:
    return value
