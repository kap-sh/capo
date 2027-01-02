"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_property

ComponentProperties: TypeAlias = dict[
    "str", "capo_amplifyuibuilder.types.component_property.ComponentProperty"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.component_property

        out[key] = capo_amplifyuibuilder.types.component_property._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> ComponentProperties:
    out: ComponentProperties = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.component_property

        out[key] = capo_amplifyuibuilder.types.component_property._deserialize_json(
            value
        )
    return out
