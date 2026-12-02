"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryFailureReason``."""

from typing import Literal, TypeAlias, cast

"""Machine-readable reason discovery failed for a given account/service, present only when `status` is `FAILED`. Clients should branch recovery logic off this enum rather than parsing `message`, whose text is informational and may change. New reasons may be added over time, so clients MUST treat any unrecognized value as `UNKNOWN` and fall back to generic handling."""
DiscoveryFailureReason: TypeAlias = Literal[
    "ACCESS_DENIED",
    "DEPENDENCY_ERROR",
    "THROTTLED",
    "INVALID_CONFIGURATION",
    "INTERNAL_ERROR",
]


# --- restJson1 ser/de ---
def serialize_json(value: DiscoveryFailureReason) -> str:
    return value


def deserialize_json(data: str) -> DiscoveryFailureReason:
    return cast(DiscoveryFailureReason, data)
