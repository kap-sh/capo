"""Generated from Smithy shape ``com.amazonaws.glue#RecipeSteps``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.recipe_step

RecipeSteps: TypeAlias = list["capo_glue.types.recipe_step.RecipeStep"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RecipeSteps) -> list:
    import capo_glue.types.recipe_step

    out: list = []
    for item in value:
        out.append(capo_glue.types.recipe_step._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> RecipeSteps:
    import capo_glue.types.recipe_step

    out: RecipeSteps = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.recipe_step._deserialize_aws_json_1_1(item))
    return out
