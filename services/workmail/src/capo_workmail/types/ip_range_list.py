"""Generated from Smithy shape ``com.amazonaws.workmail#IpRangeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.ip_range

IpRangeList: TypeAlias = list["capo_workmail.types.ip_range.IpRange"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: IpRangeList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> IpRangeList:
    return [item for item in data if item is not None]
