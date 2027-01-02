"""Generated from Smithy shape ``com.amazonaws.configservice#RelationshipList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_config_service.types.relationship

RelationshipList: TypeAlias = list[
    "capo_config_service.types.relationship.Relationship"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> RelationshipList:
    import capo_config_service.types.relationship

    out: RelationshipList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_config_service.types.relationship._deserialize_aws_json_1_1(item)
        )
    return out
