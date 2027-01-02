"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#SelectChoiceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.select_choice

SelectChoiceList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.select_choice.SelectChoice"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SelectChoiceList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> SelectChoiceList:
    return [item for item in data if item is not None]
