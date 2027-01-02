"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RegistrationTypeDefinitionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.registration_type_definition

RegistrationTypeDefinitionList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.registration_type_definition.RegistrationTypeDefinition"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> RegistrationTypeDefinitionList:
    import capo_pinpoint_sms_voice_v2.types.registration_type_definition

    out: RegistrationTypeDefinitionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.registration_type_definition._deserialize_aws_json_1_0(
                item
            )
        )
    return out
