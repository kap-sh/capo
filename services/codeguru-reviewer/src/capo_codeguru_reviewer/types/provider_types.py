"""Generated from Smithy shape ``com.amazonaws.codegurureviewer#ProviderTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codeguru_reviewer.types.provider_type

ProviderTypes: TypeAlias = list[
    "capo_codeguru_reviewer.types.provider_type.ProviderType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ProviderTypes) -> list:
    import capo_codeguru_reviewer.types.provider_type

    out: list = []
    for item in value:
        out.append(capo_codeguru_reviewer.types.provider_type._serialize_json(item))
    return out
