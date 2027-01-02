"""Generated from Smithy shape ``com.amazonaws.wellarchitected#ReviewTemplateArns``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.template_arn

ReviewTemplateArns: TypeAlias = list[
    "capo_wellarchitected.types.template_arn.TemplateArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ReviewTemplateArns) -> list:
    return list(value)
