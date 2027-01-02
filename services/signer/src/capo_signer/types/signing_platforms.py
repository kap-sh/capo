"""Generated from Smithy shape ``com.amazonaws.signer#SigningPlatforms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.signing_platform

SigningPlatforms: TypeAlias = list["capo_signer.types.signing_platform.SigningPlatform"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SigningPlatforms:
    import capo_signer.types.signing_platform

    out: SigningPlatforms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.signing_platform._deserialize_json(item))
    return out
