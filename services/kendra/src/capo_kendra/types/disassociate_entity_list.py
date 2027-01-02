"""Generated from Smithy shape ``com.amazonaws.kendra#DisassociateEntityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.entity_configuration

DisassociateEntityList: TypeAlias = list[
    "capo_kendra.types.entity_configuration.EntityConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DisassociateEntityList) -> list:
    import capo_kendra.types.entity_configuration

    out: list = []
    for item in value:
        out.append(capo_kendra.types.entity_configuration._serialize_aws_json_1_1(item))
    return out
