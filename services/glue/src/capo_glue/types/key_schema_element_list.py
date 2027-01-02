"""Generated from Smithy shape ``com.amazonaws.glue#KeySchemaElementList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.key_schema_element

KeySchemaElementList: TypeAlias = list[
    "capo_glue.types.key_schema_element.KeySchemaElement"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> KeySchemaElementList:
    import capo_glue.types.key_schema_element

    out: KeySchemaElementList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.key_schema_element._deserialize_aws_json_1_1(item))
    return out
