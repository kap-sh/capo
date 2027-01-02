"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoverySource``."""

from typing import Literal, TypeAlias, cast

"""The AWS service that is the SOURCE of discovered APIs — i.e. the front-door service type whose resources discovery crawls to find APIs. New source services may be added over time, so clients MUST treat any unrecognized value gracefully."""
DiscoverySource: TypeAlias = Literal[
    "API_GATEWAY",
    "ELB",
    "CLOUDFRONT",
]


# --- restJson1 ser/de ---
def _serialize_json(value: DiscoverySource) -> str:
    return value


def _deserialize_json(data: str) -> DiscoverySource:
    return cast(DiscoverySource, data)
