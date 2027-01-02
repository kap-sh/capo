"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateActionInputsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_action_input

TestTemplateActionInputsList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_template_action_input.TestTemplateActionInput"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestTemplateActionInputsList) -> list:
    import capo_resiliencehubv2.types.test_template_action_input

    out: list = []
    for item in value:
        out.append(
            capo_resiliencehubv2.types.test_template_action_input._serialize_json(item)
        )
    return out
