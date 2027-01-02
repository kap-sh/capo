"""Generated from Smithy shape ``com.amazonaws.mediatailor#ConfigurationAliasesRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string

ConfigurationAliasesRequest: TypeAlias = dict[
    "capo_mediatailor.types.__string.__string",
    "capo_mediatailor.types.__map_of__string.__mapOf__string",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ConfigurationAliasesRequest) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_mediatailor.types.__map_of__string

        out[key] = capo_mediatailor.types.__map_of__string._serialize_json(value)
    return out
