"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#RcsCardSuggestedActionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.rcs_suggested_action

RcsCardSuggestedActionList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.rcs_suggested_action.RcsSuggestedAction"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: RcsCardSuggestedActionList) -> list:
    import capo_pinpoint_sms_voice_v2.types.rcs_suggested_action

    out: list = []
    for item in value:
        out.append(
            capo_pinpoint_sms_voice_v2.types.rcs_suggested_action._serialize_aws_json_1_0(
                item
            )
        )
    return out
