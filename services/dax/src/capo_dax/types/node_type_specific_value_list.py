"""Generated from Smithy shape ``com.amazonaws.dax#NodeTypeSpecificValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_dax.types.node_type_specific_value

NodeTypeSpecificValueList: TypeAlias = list[
    "capo_dax.types.node_type_specific_value.NodeTypeSpecificValue"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> NodeTypeSpecificValueList:
    import capo_dax.types.node_type_specific_value

    out: NodeTypeSpecificValueList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_dax.types.node_type_specific_value._deserialize_aws_json_1_1(item)
        )
    return out
