"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#InstanceModeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.instance_mode

InstanceModeList: TypeAlias = list[
    "capo_timestream_influxdb.types.instance_mode.InstanceMode"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: InstanceModeList) -> list:
    import capo_timestream_influxdb.types.instance_mode

    out: list = []
    for item in value:
        out.append(
            capo_timestream_influxdb.types.instance_mode._serialize_aws_json_1_0(item)
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> InstanceModeList:
    import capo_timestream_influxdb.types.instance_mode

    out: InstanceModeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_timestream_influxdb.types.instance_mode._deserialize_aws_json_1_0(item)
        )
    return out
