"""Generated from Smithy shape ``com.amazonaws.ssmcontacts#DependentEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_contacts.types.dependent_entity

DependentEntityList: TypeAlias = list[
    "capo_ssm_contacts.types.dependent_entity.DependentEntity"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> DependentEntityList:
    import capo_ssm_contacts.types.dependent_entity

    out: DependentEntityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm_contacts.types.dependent_entity._deserialize_aws_json_1_1(item)
        )
    return out
