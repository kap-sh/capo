"""Generated from Smithy shape ``com.amazonaws.kendra#EntityPersonaConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.entity_persona_configuration

EntityPersonaConfigurationList: TypeAlias = list[
    "capo_kendra.types.entity_persona_configuration.EntityPersonaConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: EntityPersonaConfigurationList) -> list:
    import capo_kendra.types.entity_persona_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.entity_persona_configuration._serialize_aws_json_1_1(item)
        )
    return out
