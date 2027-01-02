"""Generated from Smithy shape ``com.amazonaws.signer#Metadata``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer.types.string

Metadata: TypeAlias = dict[
    "capo_signer.types.string.String", "capo_signer.types.string.String"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Metadata:
    out: Metadata = {}
    for key, value in data.items():
        if value is None:
            continue
        out[key] = value
    return out
