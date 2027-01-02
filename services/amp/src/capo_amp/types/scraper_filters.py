"""Generated from Smithy shape ``com.amazonaws.amp#ScraperFilters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amp.types.filter_key
    import capo_amp.types.filter_values

ScraperFilters: TypeAlias = dict[
    "capo_amp.types.filter_key.FilterKey", "capo_amp.types.filter_values.FilterValues"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ScraperFilters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amp.types.filter_values

        out[key] = capo_amp.types.filter_values._serialize_json(value)
    return out
