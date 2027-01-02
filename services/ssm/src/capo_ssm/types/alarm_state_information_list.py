"""Generated from Smithy shape ``com.amazonaws.ssm#AlarmStateInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.alarm_state_information

AlarmStateInformationList: TypeAlias = list[
    "capo_ssm.types.alarm_state_information.AlarmStateInformation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AlarmStateInformationList:
    import capo_ssm.types.alarm_state_information

    out: AlarmStateInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_ssm.types.alarm_state_information._deserialize_aws_json_1_1(item)
        )
    return out
