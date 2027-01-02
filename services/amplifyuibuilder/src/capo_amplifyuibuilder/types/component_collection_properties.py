"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentCollectionProperties``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_data_configuration

ComponentCollectionProperties: TypeAlias = dict[
    "str",
    "capo_amplifyuibuilder.types.component_data_configuration.ComponentDataConfiguration",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentCollectionProperties) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.component_data_configuration

        out[key] = (
            capo_amplifyuibuilder.types.component_data_configuration._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> ComponentCollectionProperties:
    out: ComponentCollectionProperties = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.component_data_configuration

        out[key] = (
            capo_amplifyuibuilder.types.component_data_configuration._deserialize_json(
                value
            )
        )
    return out
