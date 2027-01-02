"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentOverrides``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_overrides_value

ComponentOverrides: TypeAlias = dict[
    "str",
    "capo_amplifyuibuilder.types.component_overrides_value.ComponentOverridesValue",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentOverrides) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.component_overrides_value

        out[key] = (
            capo_amplifyuibuilder.types.component_overrides_value._serialize_json(value)
        )
    return out


def _deserialize_json(data: dict) -> ComponentOverrides:
    out: ComponentOverrides = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.component_overrides_value

        out[key] = (
            capo_amplifyuibuilder.types.component_overrides_value._deserialize_json(
                value
            )
        )
    return out
