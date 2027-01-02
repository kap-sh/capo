"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#CompositeComponentTypesResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.composite_component_type_response
    import capo_iottwinmaker.types.name

CompositeComponentTypesResponse: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.composite_component_type_response.CompositeComponentTypeResponse",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompositeComponentTypesResponse:
    out: CompositeComponentTypesResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iottwinmaker.types.composite_component_type_response

        out[key] = (
            capo_iottwinmaker.types.composite_component_type_response._deserialize_json(
                value
            )
        )
    return out
