"""Generated from Smithy shape ``com.amazonaws.directconnect#DirectConnectGatewayAssociationState``."""

from typing import Literal, TypeAlias, cast

DirectConnectGatewayAssociationState: TypeAlias = Literal[
    "associating",
    "associated",
    "disassociating",
    "disassociated",
    "updating",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DirectConnectGatewayAssociationState:
    return cast(DirectConnectGatewayAssociationState, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> DirectConnectGatewayAssociationState:
    return cast(DirectConnectGatewayAssociationState, data)
