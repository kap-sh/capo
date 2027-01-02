"""Generated from Smithy shape ``com.amazonaws.lightsail#HeaderForwardList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lightsail.types.header_enum

HeaderForwardList: TypeAlias = list["capo_lightsail.types.header_enum.HeaderEnum"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HeaderForwardList) -> list:
    import capo_lightsail.types.header_enum

    out: list = []
    for item in value:
        out.append(capo_lightsail.types.header_enum._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> HeaderForwardList:
    import capo_lightsail.types.header_enum

    out: HeaderForwardList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_lightsail.types.header_enum._deserialize_aws_json_1_1(item))
    return out
