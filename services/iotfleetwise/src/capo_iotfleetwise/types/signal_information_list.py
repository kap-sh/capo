"""Generated from Smithy shape ``com.amazonaws.iotfleetwise#SignalInformationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iotfleetwise.types.signal_information

SignalInformationList: TypeAlias = list[
    "capo_iotfleetwise.types.signal_information.SignalInformation"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: SignalInformationList) -> list:
    import capo_iotfleetwise.types.signal_information

    out: list = []
    for item in value:
        out.append(
            capo_iotfleetwise.types.signal_information._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> SignalInformationList:
    import capo_iotfleetwise.types.signal_information

    out: SignalInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_iotfleetwise.types.signal_information._deserialize_aws_json_1_0(item)
        )
    return out
