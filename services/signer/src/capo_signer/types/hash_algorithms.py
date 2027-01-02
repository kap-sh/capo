"""Generated from Smithy shape ``com.amazonaws.signer#HashAlgorithms``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.hash_algorithm

HashAlgorithms: TypeAlias = list["capo_signer.types.hash_algorithm.HashAlgorithm"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> HashAlgorithms:
    import capo_signer.types.hash_algorithm

    out: HashAlgorithms = []
    for item in data:
        if item is None:
            continue
        out.append(capo_signer.types.hash_algorithm._deserialize_json(item))
    return out
