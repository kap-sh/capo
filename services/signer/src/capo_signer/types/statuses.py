"""Generated from Smithy shape ``com.amazonaws.signer#Statuses``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.signing_profile_status

Statuses: TypeAlias = list[
    "capo_signer.types.signing_profile_status.SigningProfileStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: Statuses) -> list:
    import capo_signer.types.signing_profile_status

    out: list = []
    for item in value:
        out.append(capo_signer.types.signing_profile_status._serialize_json(item))
    return out
