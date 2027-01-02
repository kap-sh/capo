"""Generated from Smithy shape ``com.amazonaws.transfer#UpdateWebAppEndpointDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transfer.errors import SerializationError
from capo_transfer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transfer.types.update_web_app_vpc_config


class UpdateWebAppEndpointDetailsVpcMember(TypedDict, closed=True):
    Vpc: "capo_transfer.types.update_web_app_vpc_config.UpdateWebAppVpcConfig"


UpdateWebAppEndpointDetails: TypeAlias = (
    UpdateWebAppEndpointDetailsVpcMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateWebAppEndpointDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateWebAppEndpointDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Vpc" in value:
        import capo_transfer.types.update_web_app_vpc_config

        return {
            "Vpc": capo_transfer.types.update_web_app_vpc_config._serialize_aws_json_1_1(
                value["Vpc"]
            )
        }
    else:
        raise SerializationError("UpdateWebAppEndpointDetails: no variant present")
