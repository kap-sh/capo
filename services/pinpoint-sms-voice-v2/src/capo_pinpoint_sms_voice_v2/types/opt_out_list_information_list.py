"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#OptOutListInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.opt_out_list_information

OptOutListInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.opt_out_list_information.OptOutListInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> OptOutListInformationList:
    import capo_pinpoint_sms_voice_v2.types.opt_out_list_information

    out: OptOutListInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.opt_out_list_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
