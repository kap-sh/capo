"""Generated from Smithy shape ``com.amazonaws.socialmessaging#MetaLibraryTemplateButtonInputs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_socialmessaging.types.library_template_button_input

MetaLibraryTemplateButtonInputs: TypeAlias = list[
    "capo_socialmessaging.types.library_template_button_input.LibraryTemplateButtonInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: MetaLibraryTemplateButtonInputs) -> list:
    import capo_socialmessaging.types.library_template_button_input

    out: list = []
    for item in value:
        out.append(
            capo_socialmessaging.types.library_template_button_input._serialize_json(
                item
            )
        )
    return out
