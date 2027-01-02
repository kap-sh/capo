"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#TemplateVariablesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.template_variable_metadata

TemplateVariablesMap: TypeAlias = dict[
    "str",
    "capo_pinpoint_sms_voice_v2.types.template_variable_metadata.TemplateVariableMetadata",
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> TemplateVariablesMap:
    out: TemplateVariablesMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_pinpoint_sms_voice_v2.types.template_variable_metadata

        out[key] = (
            capo_pinpoint_sms_voice_v2.types.template_variable_metadata._deserialize_aws_json_1_0(
                value
            )
        )
    return out
