"""Generated from Smithy shape ``com.amazonaws.glue#Blueprints``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.blueprint

Blueprints: TypeAlias = list["capo_glue.types.blueprint.Blueprint"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> Blueprints:
    import capo_glue.types.blueprint

    out: Blueprints = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.blueprint._deserialize_aws_json_1_1(item))
    return out
