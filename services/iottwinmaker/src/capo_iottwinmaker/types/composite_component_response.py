"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#CompositeComponentResponse``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iottwinmaker.types.component_summary
    import capo_iottwinmaker.types.name

CompositeComponentResponse: TypeAlias = dict[
    "capo_iottwinmaker.types.name.Name",
    "capo_iottwinmaker.types.component_summary.ComponentSummary",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CompositeComponentResponse:
    out: CompositeComponentResponse = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_iottwinmaker.types.component_summary

        out[key] = capo_iottwinmaker.types.component_summary._deserialize_json(value)
    return out
