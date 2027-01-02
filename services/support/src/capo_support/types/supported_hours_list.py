"""Generated from Smithy shape ``com.amazonaws.support#SupportedHoursList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_support.types.supported_hour

SupportedHoursList: TypeAlias = list["capo_support.types.supported_hour.SupportedHour"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SupportedHoursList:
    import capo_support.types.supported_hour

    out: SupportedHoursList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_support.types.supported_hour._deserialize_aws_json_1_1(item))
    return out
