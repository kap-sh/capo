"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#ComponentsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_response
    import capo_iottwinmaker.types.name

ComponentsMap: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.component_response.ComponentResponse",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ComponentsMap:
    out: ComponentsMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iottwinmaker.types.component_response

        out[key] = capo_iottwinmaker.types.component_response._deserialize_json(value)
    return out
