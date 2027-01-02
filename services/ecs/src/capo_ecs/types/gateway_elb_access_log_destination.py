"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayElbAccessLogDestination``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ecs.errors import DeserializationError, SerializationError
from capo_ecs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ecs.types.gateway_elb_access_log_s3_destination


class GatewayElbAccessLogDestinationS3Member(TypedDict, closed=True):
    s3: "capo_ecs.types.gateway_elb_access_log_s3_destination.GatewayElbAccessLogS3Destination"


GatewayElbAccessLogDestination: TypeAlias = (
    GatewayElbAccessLogDestinationS3Member | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GatewayElbAccessLogDestination) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GatewayElbAccessLogDestination: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "s3" in value:
        import capo_ecs.types.gateway_elb_access_log_s3_destination

        return {
            "s3": capo_ecs.types.gateway_elb_access_log_s3_destination._serialize_aws_json_1_1(
                value["s3"]
            )
        }
    else:
        raise SerializationError("GatewayElbAccessLogDestination: no variant present")


def _deserialize_aws_json_1_1(data: dict) -> GatewayElbAccessLogDestination:
    if data.get("s3") is not None:
        import capo_ecs.types.gateway_elb_access_log_s3_destination

        return {
            "s3": capo_ecs.types.gateway_elb_access_log_s3_destination._deserialize_aws_json_1_1(
                data["s3"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "GatewayElbAccessLogDestination: no recognized variant key"
        )
