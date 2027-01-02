"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#TemplateInputList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.template_input

TemplateInputList: TypeAlias = list[
    "capo_migrationhuborchestrator.types.template_input.TemplateInput"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateInputList:
    import capo_migrationhuborchestrator.types.template_input

    out: TemplateInputList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_migrationhuborchestrator.types.template_input._deserialize_json(item)
        )
    return out
