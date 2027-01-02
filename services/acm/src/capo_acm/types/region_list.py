"""Generated from Smithy shape ``com.amazonaws.acm#RegionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.region

RegionList: TypeAlias = list["capo_acm.types.region.Region"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: RegionList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> RegionList:
    return [item for item in data if item is not None]
