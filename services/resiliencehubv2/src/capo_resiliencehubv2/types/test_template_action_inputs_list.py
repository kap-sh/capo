"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateActionInputsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_action_input

TestTemplateActionInputsList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_template_action_input.TestTemplateActionInput"
]


# --- restJson1 ser/de ---
def serialize_json(value: TestTemplateActionInputsList) -> list:
    import capo_resiliencehubv2.types.test_template_action_input

    out: list = []
    for item in value:
        out.append(
            capo_resiliencehubv2.types.test_template_action_input.serialize_json(item)
        )
    return out


def deserialize_json(data: list) -> TestTemplateActionInputsList:
    import capo_resiliencehubv2.types.test_template_action_input

    out: TestTemplateActionInputsList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_resiliencehubv2.types.test_template_action_input.deserialize_json(item)
        )
    return out
