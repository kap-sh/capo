"""Generated from Smithy shape ``com.amazonaws.mediaconvert#DescribeEndpointsMode``."""

from typing import Literal, TypeAlias

"""Optional field, defaults to DEFAULT. Specify DEFAULT for this operation to return your endpoints if any exist, or to create an endpoint for you and return it if one doesn't already exist. Specify GET_ONLY to return your endpoints if any exist, or an empty list if none exist."""
DescribeEndpointsMode: TypeAlias = Literal[
    "DEFAULT",
    "GET_ONLY",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DescribeEndpointsMode) -> str:
    return value
