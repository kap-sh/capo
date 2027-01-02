"""Generated from Smithy shape ``com.amazonaws.s3outposts#EndpointAccessType``."""

from typing import Literal, TypeAlias, cast

EndpointAccessType: TypeAlias = Literal[
    "Private",
    "CustomerOwnedIp",
]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointAccessType) -> str:
    return value


def _deserialize_json(data: str) -> EndpointAccessType:
    return cast(EndpointAccessType, data)
