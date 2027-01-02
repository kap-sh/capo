"""Generated from Smithy shape ``com.amazonaws.kendra#EntityFilter``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.alfresco_entity

EntityFilter: TypeAlias = list["capo_kendra.types.alfresco_entity.AlfrescoEntity"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntityFilter) -> list:
    import capo_kendra.types.alfresco_entity

    out: list = []
    for item in value:
        out.append(capo_kendra.types.alfresco_entity._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> EntityFilter:
    import capo_kendra.types.alfresco_entity

    out: EntityFilter = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.alfresco_entity._deserialize_aws_json_1_1(item))
    return out
