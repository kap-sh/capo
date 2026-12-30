"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateAliasList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.template_alias

TemplateAliasList: TypeAlias = list[
    "capo_quicksight.types.template_alias.TemplateAlias"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> TemplateAliasList:
    import capo_quicksight.types.template_alias

    out: TemplateAliasList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.template_alias.deserialize_json(item))
    return out
