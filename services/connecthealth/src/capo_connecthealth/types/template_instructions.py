"""Generated from Smithy shape ``com.amazonaws.connecthealth#TemplateInstructions``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_connecthealth.types.template_section_instruction

TemplateInstructions: TypeAlias = list[
    "capo_connecthealth.types.template_section_instruction.TemplateSectionInstruction"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateInstructions) -> list:
    import capo_connecthealth.types.template_section_instruction

    out: list = []
    for item in value:
        out.append(
            capo_connecthealth.types.template_section_instruction._serialize_json(item)
        )
    return out


def _redact_sensitive(value: TemplateInstructions) -> list[Any]:
    import capo_connecthealth.types.template_section_instruction

    return [
        capo_connecthealth.types.template_section_instruction._redact_sensitive(item)
        for item in value
    ]
