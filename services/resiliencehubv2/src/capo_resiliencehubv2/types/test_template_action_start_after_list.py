"""Generated from Smithy shape ``com.amazonaws.resiliencehubv2#TestTemplateActionStartAfterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_resiliencehubv2.types.test_template_action_name

TestTemplateActionStartAfterList: TypeAlias = list[
    "capo_resiliencehubv2.types.test_template_action_name.TestTemplateActionName"
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestTemplateActionStartAfterList) -> list:
    return list(value)


def _deserialize_json(data: list) -> TestTemplateActionStartAfterList:
    return [item for item in data if item is not None]
