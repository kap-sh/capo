"""Generated from Smithy shape ``com.amazonaws.marketplacedeployment#DeliveryOptionType``."""

from typing import Literal, TypeAlias

"""<p>The delivery option type of a deployment configuration.</p>"""
DeliveryOptionType: TypeAlias = Literal["data-as-a-service",]


# --- restJson1 ser/de ---
def _serialize_json(value: DeliveryOptionType) -> str:
    return value
