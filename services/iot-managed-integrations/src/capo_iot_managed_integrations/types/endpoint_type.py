"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#EndpointType``."""

from typing import Literal, TypeAlias, cast

EndpointType: TypeAlias = Literal["LAMBDA",]


# --- restJson1 ser/de ---
def _serialize_json(value: EndpointType) -> str:
    return value


def _deserialize_json(data: str) -> EndpointType:
    return cast(EndpointType, data)
