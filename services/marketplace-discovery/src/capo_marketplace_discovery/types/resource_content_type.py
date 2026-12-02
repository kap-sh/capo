"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ResourceContentType``."""

from typing import Literal, TypeAlias, cast

"""<p>The format of a resource value. This field has one of the following values:</p> <dl> <dt>EMAIL</dt> <dd> <p>An email address.</p> </dd> <dt>LINK</dt> <dd> <p>A URL.</p> </dd> <dt>OTHER</dt> <dd> <p>Text in another format.</p> </dd> <dt>PHONE_NUMBER</dt> <dd> <p>A phone number.</p> </dd> </dl>"""
ResourceContentType: TypeAlias = Literal[
    "EMAIL",
    "PHONE_NUMBER",
    "LINK",
    "OTHER",
]


# --- restJson1 ser/de ---
def serialize_json(value: ResourceContentType) -> str:
    return value


def deserialize_json(data: str) -> ResourceContentType:
    return cast(ResourceContentType, data)
