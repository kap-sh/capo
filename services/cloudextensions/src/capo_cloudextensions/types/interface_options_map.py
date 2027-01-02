"""Generated from Smithy shape ``com.amazonaws.cloudextensions#InterfaceOptionsMap``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_cloudextensions.types.interface_id
    import capo_cloudextensions.types.interface_options

InterfaceOptionsMap: TypeAlias = dict[
    "capo_cloudextensions.types.interface_id.InterfaceId",
    "capo_cloudextensions.types.interface_options.InterfaceOptions",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: InterfaceOptionsMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_cloudextensions.types.interface_options

        out[key] = capo_cloudextensions.types.interface_options._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> InterfaceOptionsMap:
    out: InterfaceOptionsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_cloudextensions.types.interface_options

        out[key] = capo_cloudextensions.types.interface_options._deserialize_json(value)
    return out


def _redact_sensitive(value: InterfaceOptionsMap) -> dict[str, Any]:
    import capo_cloudextensions.types.interface_options

    return {
        key: capo_cloudextensions.types.interface_options._redact_sensitive(item)
        for key, item in value.items()
    }
