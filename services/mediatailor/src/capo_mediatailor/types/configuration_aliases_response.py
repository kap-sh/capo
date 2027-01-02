"""Generated from Smithy shape ``com.amazonaws.mediatailor#ConfigurationAliasesResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string

ConfigurationAliasesResponse: TypeAlias = dict[
    "capo_mediatailor.types.__string.__string",
    "capo_mediatailor.types.__map_of__string.__mapOf__string",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigurationAliasesResponse:
    out: ConfigurationAliasesResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_mediatailor.types.__map_of__string

        out[key] = capo_mediatailor.types.__map_of__string._deserialize_json(value)
    return out
