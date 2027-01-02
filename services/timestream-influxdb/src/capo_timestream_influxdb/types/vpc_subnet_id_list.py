"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#VpcSubnetIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.vpc_subnet_id

VpcSubnetIdList: TypeAlias = list[
    "capo_timestream_influxdb.types.vpc_subnet_id.VpcSubnetId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: VpcSubnetIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> VpcSubnetIdList:
    return [item for item in data if item is not None]
