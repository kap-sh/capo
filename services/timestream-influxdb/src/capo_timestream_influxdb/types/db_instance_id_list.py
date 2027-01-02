"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#DbInstanceIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.db_instance_id

DbInstanceIdList: TypeAlias = list[
    "capo_timestream_influxdb.types.db_instance_id.DbInstanceId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DbInstanceIdList) -> list:
    return list(value)
