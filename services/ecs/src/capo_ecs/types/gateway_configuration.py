"""Generated from Smithy shape ``com.amazonaws.ecs#GatewayConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ecs.errors import SerializationError
from capo_ecs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ecs.types.host_shared_alb_configuration


class GatewayConfigurationHostSharedAlbMember(TypedDict, closed=True):
    hostSharedAlb: (
        "capo_ecs.types.host_shared_alb_configuration.HostSharedAlbConfiguration"
    )


GatewayConfiguration: TypeAlias = (
    GatewayConfigurationHostSharedAlbMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GatewayConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"GatewayConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "hostSharedAlb" in value:
        import capo_ecs.types.host_shared_alb_configuration

        return {
            "hostSharedAlb": capo_ecs.types.host_shared_alb_configuration._serialize_aws_json_1_1(
                value["hostSharedAlb"]
            )
        }
    else:
        raise SerializationError("GatewayConfiguration: no variant present")
