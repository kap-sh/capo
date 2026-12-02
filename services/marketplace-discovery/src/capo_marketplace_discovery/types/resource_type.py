"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ResourceType``."""

from typing import Literal, TypeAlias, cast

"""<p>The category of a resource. This field has one of the following values:</p> <dl> <dt>MANUFACTURER_INSTRUCTIONS</dt> <dd> <p>Usage instructions from the seller.</p> </dd> <dt>MANUFACTURER_SUPPORT</dt> <dd> <p>Support information from the seller.</p> </dd> </dl>"""
ResourceType: TypeAlias = Literal[
    "MANUFACTURER_SUPPORT",
    "MANUFACTURER_INSTRUCTIONS",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceType) -> str:
    return value


def deserialize_json(data: str) -> ResourceType:
    return cast(ResourceType, data)
