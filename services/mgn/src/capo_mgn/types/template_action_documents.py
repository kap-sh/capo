"""Generated from Smithy shape ``com.amazonaws.mgn#TemplateActionDocuments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mgn.types.template_action_document

TemplateActionDocuments: TypeAlias = list[
    "capo_mgn.types.template_action_document.TemplateActionDocument"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> TemplateActionDocuments:
    import capo_mgn.types.template_action_document

    out: TemplateActionDocuments = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mgn.types.template_action_document._deserialize_json(item))
    return out
