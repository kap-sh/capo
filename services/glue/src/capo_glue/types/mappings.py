"""Generated from Smithy shape ``com.amazonaws.glue#Mappings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.mapping

Mappings: TypeAlias = list["capo_glue.types.mapping.Mapping"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Mappings) -> list:
    import capo_glue.types.mapping

    out: list = []
    for item in value:
        out.append(capo_glue.types.mapping._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> Mappings:
    import capo_glue.types.mapping

    out: Mappings = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.mapping._deserialize_aws_json_1_1(item))
    return out
