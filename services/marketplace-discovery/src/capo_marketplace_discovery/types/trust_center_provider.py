"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#TrustCenterProvider``."""

from typing import Literal, TypeAlias, cast

"""<p>The provider hosting a trust center.</p>"""
TrustCenterProvider: TypeAlias = Literal[
    "DRATA",
    "VANTA",
    "OTHER",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> TrustCenterProvider:
    return cast(TrustCenterProvider, data)
