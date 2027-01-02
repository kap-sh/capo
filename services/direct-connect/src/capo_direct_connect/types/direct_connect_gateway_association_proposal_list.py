"""Generated from Smithy shape ``com.amazonaws.directconnect#DirectConnectGatewayAssociationProposalList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_association_proposal

DirectConnectGatewayAssociationProposalList: TypeAlias = list[
    "capo_direct_connect.types.direct_connect_gateway_association_proposal.DirectConnectGatewayAssociationProposal"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> DirectConnectGatewayAssociationProposalList:
    import capo_direct_connect.types.direct_connect_gateway_association_proposal

    out: DirectConnectGatewayAssociationProposalList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.direct_connect_gateway_association_proposal._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DirectConnectGatewayAssociationProposalList:
    import capo_direct_connect.types.direct_connect_gateway_association_proposal

    out: DirectConnectGatewayAssociationProposalList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_direct_connect.types.direct_connect_gateway_association_proposal._deserialize_cbor(
                item
            )
        )
    return out
