"""Generated from Smithy shape ``com.amazonaws.pinpoint#MapOfAddressConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint.types.__string
    import capo_pinpoint.types.address_configuration

MapOfAddressConfiguration: TypeAlias = dict[
    "capo_pinpoint.types.__string.__string",
    "capo_pinpoint.types.address_configuration.AddressConfiguration",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: MapOfAddressConfiguration) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_pinpoint.types.address_configuration

        out[key] = capo_pinpoint.types.address_configuration._serialize_json(value)
    return out
