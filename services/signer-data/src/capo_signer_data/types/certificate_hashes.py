"""Generated from Smithy shape ``com.amazonaws.signerdata#CertificateHashes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer_data.types.certificate_hash

CertificateHashes: TypeAlias = list[
    "capo_signer_data.types.certificate_hash.CertificateHash"
]


# --- restJson1 ser/de ---
def _serialize_json(value: CertificateHashes) -> list:
    return list(value)
