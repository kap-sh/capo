"""Generated from Smithy shape ``com.amazonaws.transfer#WebAppEndpointDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_transfer.errors import SerializationError
from capo_transfer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_transfer.types.web_app_vpc_config


class WebAppEndpointDetailsVpcMember(TypedDict, closed=True):
    Vpc: "capo_transfer.types.web_app_vpc_config.WebAppVpcConfig"


WebAppEndpointDetails: TypeAlias = WebAppEndpointDetailsVpcMember | UnknownUnionMember


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: WebAppEndpointDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"WebAppEndpointDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Vpc" in value:
        import capo_transfer.types.web_app_vpc_config

        return {
            "Vpc": capo_transfer.types.web_app_vpc_config._serialize_aws_json_1_1(
                value["Vpc"]
            )
        }
    else:
        raise SerializationError("WebAppEndpointDetails: no variant present")
