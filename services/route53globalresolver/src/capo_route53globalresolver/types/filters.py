"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#Filters``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_route53globalresolver.types.strings

Filters: TypeAlias = dict["str", "capo_route53globalresolver.types.strings.Strings"]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: Filters) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_route53globalresolver.types.strings

        out[key] = capo_route53globalresolver.types.strings._serialize_json(value)
    return out
