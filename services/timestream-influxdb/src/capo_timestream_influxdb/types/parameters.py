"""Generated from Smithy shape ``com.amazonaws.timestreaminfluxdb#Parameters``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_timestream_influxdb.errors import DeserializationError, SerializationError
from capo_timestream_influxdb.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_timestream_influxdb.types.influx_d_bv2_parameters
    import capo_timestream_influxdb.types.influx_d_bv3_core_parameters
    import capo_timestream_influxdb.types.influx_d_bv3_enterprise_parameters


class ParametersInfluxDBv2Member(TypedDict, closed=True):
    InfluxDBv2: (
        "capo_timestream_influxdb.types.influx_d_bv2_parameters.InfluxDBv2Parameters"
    )


class ParametersInfluxDBv3CoreMember(TypedDict, closed=True):
    InfluxDBv3Core: "capo_timestream_influxdb.types.influx_d_bv3_core_parameters.InfluxDBv3CoreParameters"


class ParametersInfluxDBv3EnterpriseMember(TypedDict, closed=True):
    InfluxDBv3Enterprise: "capo_timestream_influxdb.types.influx_d_bv3_enterprise_parameters.InfluxDBv3EnterpriseParameters"


Parameters: TypeAlias = (
    ParametersInfluxDBv2Member
    | ParametersInfluxDBv3CoreMember
    | ParametersInfluxDBv3EnterpriseMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: Parameters) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"Parameters: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "InfluxDBv2" in value:
        import capo_timestream_influxdb.types.influx_d_bv2_parameters

        return {
            "InfluxDBv2": capo_timestream_influxdb.types.influx_d_bv2_parameters._serialize_aws_json_1_0(
                value["InfluxDBv2"]
            )
        }
    elif "InfluxDBv3Core" in value:
        import capo_timestream_influxdb.types.influx_d_bv3_core_parameters

        return {
            "InfluxDBv3Core": capo_timestream_influxdb.types.influx_d_bv3_core_parameters._serialize_aws_json_1_0(
                value["InfluxDBv3Core"]
            )
        }
    elif "InfluxDBv3Enterprise" in value:
        import capo_timestream_influxdb.types.influx_d_bv3_enterprise_parameters

        return {
            "InfluxDBv3Enterprise": capo_timestream_influxdb.types.influx_d_bv3_enterprise_parameters._serialize_aws_json_1_0(
                value["InfluxDBv3Enterprise"]
            )
        }
    else:
        raise SerializationError("Parameters: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> Parameters:
    if data.get("InfluxDBv2") is not None:
        import capo_timestream_influxdb.types.influx_d_bv2_parameters

        return {
            "InfluxDBv2": capo_timestream_influxdb.types.influx_d_bv2_parameters._deserialize_aws_json_1_0(
                data["InfluxDBv2"]
            )
        }
    elif data.get("InfluxDBv3Core") is not None:
        import capo_timestream_influxdb.types.influx_d_bv3_core_parameters

        return {
            "InfluxDBv3Core": capo_timestream_influxdb.types.influx_d_bv3_core_parameters._deserialize_aws_json_1_0(
                data["InfluxDBv3Core"]
            )
        }
    elif data.get("InfluxDBv3Enterprise") is not None:
        import capo_timestream_influxdb.types.influx_d_bv3_enterprise_parameters

        return {
            "InfluxDBv3Enterprise": capo_timestream_influxdb.types.influx_d_bv3_enterprise_parameters._deserialize_aws_json_1_0(
                data["InfluxDBv3Enterprise"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("Parameters: no recognized variant key")
