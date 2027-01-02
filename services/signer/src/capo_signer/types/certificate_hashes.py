"""Generated from Smithy shape ``com.amazonaws.signer#CertificateHashes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.string

CertificateHashes: TypeAlias = list["capo_signer.types.string.String"]


# --- restJson1 ser/de ---
def _serialize_json(value: CertificateHashes) -> list:
    return list(value)
