"""Generated from Smithy shape ``com.amazonaws.kendra#FailedEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.failed_entity

FailedEntityList: TypeAlias = list["capo_kendra.types.failed_entity.FailedEntity"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> FailedEntityList:
    import capo_kendra.types.failed_entity

    out: FailedEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_kendra.types.failed_entity._deserialize_aws_json_1_1(item))
    return out
