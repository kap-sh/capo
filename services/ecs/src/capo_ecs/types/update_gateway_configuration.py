"""Generated from Smithy shape ``com.amazonaws.ecs#UpdateGatewayConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_ecs.errors import SerializationError
from capo_ecs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_ecs.types.update_gateway_alb_configuration


class UpdateGatewayConfigurationHostSharedAlbMember(TypedDict, closed=True):
    hostSharedAlb: (
        "capo_ecs.types.update_gateway_alb_configuration.UpdateGatewayAlbConfiguration"
    )


UpdateGatewayConfiguration: TypeAlias = (
    UpdateGatewayConfigurationHostSharedAlbMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateGatewayConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateGatewayConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "hostSharedAlb" in value:
        import capo_ecs.types.update_gateway_alb_configuration

        return {
            "hostSharedAlb": capo_ecs.types.update_gateway_alb_configuration._serialize_aws_json_1_1(
                value["hostSharedAlb"]
            )
        }
    else:
        raise SerializationError("UpdateGatewayConfiguration: no variant present")
