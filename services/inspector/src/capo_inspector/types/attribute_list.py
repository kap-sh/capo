"""Generated from Smithy shape ``com.amazonaws.inspector#AttributeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_inspector.types.attribute

AttributeList: TypeAlias = list["capo_inspector.types.attribute.Attribute"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AttributeList) -> list:
    import capo_inspector.types.attribute

    out: list = []
    for item in value:
        out.append(capo_inspector.types.attribute._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> AttributeList:
    import capo_inspector.types.attribute

    out: AttributeList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_inspector.types.attribute._deserialize_aws_json_1_1(item))
    return out
