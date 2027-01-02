"""Generated from Smithy shape ``com.amazonaws.amplifyuibuilder#ComponentEvents``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifyuibuilder.types.component_event

ComponentEvents: TypeAlias = dict[
    "str", "capo_amplifyuibuilder.types.component_event.ComponentEvent"
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentEvents) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_amplifyuibuilder.types.component_event

        out[key] = capo_amplifyuibuilder.types.component_event._serialize_json(value)
    return out


def _deserialize_json(data: dict) -> ComponentEvents:
    out: ComponentEvents = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_amplifyuibuilder.types.component_event

        out[key] = capo_amplifyuibuilder.types.component_event._deserialize_json(value)
    return out
