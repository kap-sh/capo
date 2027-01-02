"""Generated from Smithy shape ``com.amazonaws.quicksight#TemplateErrorList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.template_error

TemplateErrorList: TypeAlias = list[
    "capo_quicksight.types.template_error.TemplateError"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateErrorList:
    import capo_quicksight.types.template_error

    out: TemplateErrorList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_quicksight.types.template_error._deserialize_json(item))
    return out
