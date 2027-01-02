"""Generated from Smithy shape ``com.amazonaws.codeartifact#AssetHashes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeartifact.types.hash_algorithm
    import capo_codeartifact.types.hash_value

AssetHashes: TypeAlias = dict[
    "capo_codeartifact.types.hash_algorithm.HashAlgorithm",
    "capo_codeartifact.types.hash_value.HashValue",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetHashes:
    out: AssetHashes = {}
    for key, value in data.items():
        import capo_codeartifact.types.hash_algorithm

        if value is None:
            continue
        out[capo_codeartifact.types.hash_algorithm._deserialize_json(key)] = value
    return out
