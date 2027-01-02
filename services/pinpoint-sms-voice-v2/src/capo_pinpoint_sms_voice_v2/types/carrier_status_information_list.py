"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#CarrierStatusInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.carrier_status_information

CarrierStatusInformationList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.carrier_status_information.CarrierStatusInformation"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> CarrierStatusInformationList:
    import capo_pinpoint_sms_voice_v2.types.carrier_status_information

    out: CarrierStatusInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_pinpoint_sms_voice_v2.types.carrier_status_information._deserialize_aws_json_1_0(
                item
            )
        )
    return out
