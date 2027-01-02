"""Generated from Smithy shape ``com.amazonaws.pinpointsmsvoicev2#IsoCountryCodeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_pinpoint_sms_voice_v2.types.iso_country_code

IsoCountryCodeList: TypeAlias = list[
    "capo_pinpoint_sms_voice_v2.types.iso_country_code.IsoCountryCode"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: IsoCountryCodeList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> IsoCountryCodeList:
    return [item for item in data if item is not None]
