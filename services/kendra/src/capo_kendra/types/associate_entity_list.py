"""Generated from Smithy shape ``com.amazonaws.kendra#AssociateEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.entity_configuration

AssociateEntityList: TypeAlias = list[
    "capo_kendra.types.entity_configuration.EntityConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AssociateEntityList) -> list:
    import capo_kendra.types.entity_configuration

    out: list = []
    for item in value:
        out.append(capo_kendra.types.entity_configuration._serialize_aws_json_1_1(item))
    return out
