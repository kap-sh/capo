"""Generated from Smithy shape ``com.amazonaws.customerprofiles#RecommenderContext``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.context_key
    import capo_customer_profiles.types.string1_to255

RecommenderContext: TypeAlias = dict[
    "capo_customer_profiles.types.context_key.ContextKey",
    "capo_customer_profiles.types.string1_to255.string1To255",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: RecommenderContext) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        out[key] = value
    return out
