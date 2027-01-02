"""Generated from Smithy shape ``com.amazonaws.securityagent#IpAddressType``."""

from typing import Literal, TypeAlias

"""<p>The IP address type of a resource gateway.</p>"""
IpAddressType: TypeAlias = Literal[
    "IPV4",
    "IPV6",
    "DUAL_STACK",
]


# --- restJson1 ser/de ---
def _serialize_json(value: IpAddressType) -> str:
    return value
