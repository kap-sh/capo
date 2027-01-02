"""Generated from Smithy shape ``com.amazonaws.ecr#AttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.attribute

AttributeList: TypeAlias = list["capo_ecr.types.attribute.Attribute"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AttributeList:
    import capo_ecr.types.attribute

    out: AttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.attribute._deserialize_aws_json_1_1(item))
    return out
