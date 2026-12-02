"""Generated from Smithy shape ``com.amazonaws.acm#RootHierarchyTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.root_hierarchy_type

RootHierarchyTypes: TypeAlias = list[
    "capo_acm.types.root_hierarchy_type.RootHierarchyType"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: RootHierarchyTypes) -> list:
    import capo_acm.types.root_hierarchy_type

    out: list = []
    for item in value:
        out.append(capo_acm.types.root_hierarchy_type.serialize_aws_json_1_1(item))
    return out


def deserialize_aws_json_1_1(data: list) -> RootHierarchyTypes:
    import capo_acm.types.root_hierarchy_type

    out: RootHierarchyTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_acm.types.root_hierarchy_type.deserialize_aws_json_1_1(item))
    return out
