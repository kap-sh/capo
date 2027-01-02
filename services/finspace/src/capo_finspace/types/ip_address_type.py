"""Generated from Smithy shape ``com.amazonaws.finspace#IPAddressType``."""

from typing import Literal, TypeAlias, cast

IPAddressType: TypeAlias = Literal["IP_V4",]


# --- restJson1 ser/de ---
def _serialize_json(value: IPAddressType) -> str:
    return value


def _deserialize_json(data: str) -> IPAddressType:
    return cast(IPAddressType, data)
