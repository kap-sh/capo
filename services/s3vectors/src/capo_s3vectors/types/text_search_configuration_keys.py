"""Generated from Smithy shape ``com.amazonaws.s3vectors#TextSearchConfigurationKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_s3vectors.types.text_search_configuration_key

TextSearchConfigurationKeys: TypeAlias = list[
    "capo_s3vectors.types.text_search_configuration_key.TextSearchConfigurationKey"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TextSearchConfigurationKeys) -> list:
    import capo_s3vectors.types.text_search_configuration_key

    out: list = []
    for item in value:
        out.append(
            capo_s3vectors.types.text_search_configuration_key._serialize_json(item)
        )
    return out
