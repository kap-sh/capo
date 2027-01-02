"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterControlDomain``."""

from typing import Literal, TypeAlias, cast

"""<p>A broad classification of trust center controls.</p>"""
TrustCenterControlDomain: TypeAlias = Literal[
    "SECURITY",
    "AI_GOVERNANCE",
    "RESILIENCE",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> TrustCenterControlDomain:
    return cast(TrustCenterControlDomain, data)
