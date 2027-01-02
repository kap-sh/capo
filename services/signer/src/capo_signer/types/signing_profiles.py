"""Generated from Smithy shape ``com.amazonaws.signer#SigningProfiles``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.signing_profile

SigningProfiles: TypeAlias = list["capo_signer.types.signing_profile.SigningProfile"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> SigningProfiles:
    import capo_signer.types.signing_profile

    out: SigningProfiles = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.signing_profile._deserialize_json(item))
    return out
