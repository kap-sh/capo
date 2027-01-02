"""Generated from Smithy shape ``com.amazonaws.gamelift#VpcPeeringAuthorizationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_gamelift.types.vpc_peering_authorization

VpcPeeringAuthorizationList: TypeAlias = list[
    "capo_gamelift.types.vpc_peering_authorization.VpcPeeringAuthorization"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> VpcPeeringAuthorizationList:
    import capo_gamelift.types.vpc_peering_authorization

    out: VpcPeeringAuthorizationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.vpc_peering_authorization._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> VpcPeeringAuthorizationList:
    import capo_gamelift.types.vpc_peering_authorization

    out: VpcPeeringAuthorizationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_gamelift.types.vpc_peering_authorization._deserialize_cbor(item)
        )
    return out
