"""Generated from Smithy shape ``com.amazonaws.signer#EncryptionAlgorithms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.encryption_algorithm

EncryptionAlgorithms: TypeAlias = list[
    "capo_signer.types.encryption_algorithm.EncryptionAlgorithm"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> EncryptionAlgorithms:
    import capo_signer.types.encryption_algorithm

    out: EncryptionAlgorithms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.encryption_algorithm._deserialize_json(item))
    return out
