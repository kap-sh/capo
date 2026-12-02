"""Generated from Smithy shape ``com.amazonaws.glue#LineageNodeReferenceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.lineage_node_reference

LineageNodeReferenceList: TypeAlias = list[
    "capo_glue.types.lineage_node_reference.LineageNodeReference"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: LineageNodeReferenceList) -> list:
    import capo_glue.types.lineage_node_reference

    out: list = []
    for item in value:
        out.append(capo_glue.types.lineage_node_reference.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> LineageNodeReferenceList:
    import capo_glue.types.lineage_node_reference

    out: LineageNodeReferenceList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_glue.types.lineage_node_reference.deserialize_aws_json_1_1(item)
        )
    return out
