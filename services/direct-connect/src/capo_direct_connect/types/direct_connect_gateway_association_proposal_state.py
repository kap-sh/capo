"""Generated from Smithy shape ``com.amazonaws.directconnect#DirectConnectGatewayAssociationProposalState``."""

from typing import Literal, TypeAlias, cast

DirectConnectGatewayAssociationProposalState: TypeAlias = Literal[
    "requested",
    "accepted",
    "deleted",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: str,
) -> DirectConnectGatewayAssociationProposalState:
    return cast(DirectConnectGatewayAssociationProposalState, data)


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: str) -> DirectConnectGatewayAssociationProposalState:
    return cast(DirectConnectGatewayAssociationProposalState, data)
