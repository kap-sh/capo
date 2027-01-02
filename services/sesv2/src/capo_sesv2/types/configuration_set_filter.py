"""Generated from Smithy shape ``com.amazonaws.sesv2#ConfigurationSetFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sesv2.types.configuration_set_filter_key
    import capo_sesv2.types.configuration_set_filter_value

ConfigurationSetFilter: TypeAlias = dict[
    "capo_sesv2.types.configuration_set_filter_key.ConfigurationSetFilterKey",
    "capo_sesv2.types.configuration_set_filter_value.ConfigurationSetFilterValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ConfigurationSetFilter) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_sesv2.types.configuration_set_filter_key

        out[capo_sesv2.types.configuration_set_filter_key._serialize_json(key)] = value
    return out
