"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#CompositeComponentTypesRequest``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.composite_component_type_request
    import capo_iottwinmaker.types.name

CompositeComponentTypesRequest: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.composite_component_type_request.CompositeComponentTypeRequest",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: CompositeComponentTypesRequest) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_iottwinmaker.types.composite_component_type_request

        out[key] = (
            capo_iottwinmaker.types.composite_component_type_request._serialize_json(
                value
            )
        )
    return out
