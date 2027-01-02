"""Generated from Smithy shape ``com.amazonaws.networkmanager#SseConnectPartnerLinkStatus``."""

from typing import Literal, TypeAlias, cast

SseConnectPartnerLinkStatus: TypeAlias = Literal[
    "PENDING",
    "LINKED",
    "NOT_LINKED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> SseConnectPartnerLinkStatus:
    return cast(SseConnectPartnerLinkStatus, data)
