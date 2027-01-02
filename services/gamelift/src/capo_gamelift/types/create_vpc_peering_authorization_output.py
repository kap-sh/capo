"""Generated from Smithy shape ``com.amazonaws.gamelift#CreateVpcPeeringAuthorizationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.vpc_peering_authorization


class CreateVpcPeeringAuthorizationOutput(TypedDict, closed=True):
    vpc_peering_authorization: NotRequired[
        "capo_gamelift.types.vpc_peering_authorization.VpcPeeringAuthorization"
    ]
    """<p>Details on the requested VPC peering authorization, including expiration.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateVpcPeeringAuthorizationOutput:
    out: CreateVpcPeeringAuthorizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("VpcPeeringAuthorization") is not None:
        import capo_gamelift.types.vpc_peering_authorization

        out["vpc_peering_authorization"] = (
            capo_gamelift.types.vpc_peering_authorization._deserialize_aws_json_1_1(
                data["VpcPeeringAuthorization"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateVpcPeeringAuthorizationOutput:
    out: CreateVpcPeeringAuthorizationOutput = {}  # type: ignore[typeddict-item]
    if data.get("VpcPeeringAuthorization") is not None:
        import capo_gamelift.types.vpc_peering_authorization

        out["vpc_peering_authorization"] = (
            capo_gamelift.types.vpc_peering_authorization._deserialize_cbor(
                data["VpcPeeringAuthorization"]
            )
        )
    return out
