"""Generated from Smithy shape ``com.amazonaws.outposts#QuotePricingType``."""

from typing import Literal, TypeAlias, cast

QuotePricingType: TypeAlias = Literal["SUBSCRIPTION",]


# --- restJson1 ser/de ---
def deserialize_json(data: str) -> QuotePricingType:
    return cast(QuotePricingType, data)
