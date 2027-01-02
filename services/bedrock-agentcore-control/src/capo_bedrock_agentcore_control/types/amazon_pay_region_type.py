"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#AmazonPayRegionType``."""

from typing import Literal, TypeAlias, cast

"""Amazon Pay region. Picks the API host and the x-amz-pay-region value."""
AmazonPayRegionType: TypeAlias = Literal[
    "NA",
    "EU",
]


# --- restJson1 ser/de ---
def _serialize_json(value: AmazonPayRegionType) -> str:
    return value


def _deserialize_json(data: str) -> AmazonPayRegionType:
    return cast(AmazonPayRegionType, data)
