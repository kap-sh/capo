"""Generated from Smithy shape ``com.amazonaws.apiportal#WafStatus``."""

from typing import Literal, TypeAlias, cast

"""Whether a WAF web ACL is attached to the API's front-door service."""
WafStatus: TypeAlias = Literal[
    "ENABLED",
    "DISABLED",
]


# --- restJson1 ser/de ---
def serialize_json(value: WafStatus) -> str:
    return value


def deserialize_json(data: str) -> WafStatus:
    return cast(WafStatus, data)
