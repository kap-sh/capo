"""Generated from Smithy shape ``com.amazonaws.directconnect#DeleteDirectConnectGatewayAssociationProposalResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_association_proposal


class DeleteDirectConnectGatewayAssociationProposalResult(TypedDict, closed=True):
    direct_connect_gateway_association_proposal: NotRequired[
        "capo_direct_connect.types.direct_connect_gateway_association_proposal.DirectConnectGatewayAssociationProposal"
    ]
    """<p>The ID of the associated gateway.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DeleteDirectConnectGatewayAssociationProposalResult:
    out: DeleteDirectConnectGatewayAssociationProposalResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGatewayAssociationProposal") is not None:
        import capo_direct_connect.types.direct_connect_gateway_association_proposal

        out["direct_connect_gateway_association_proposal"] = (
            capo_direct_connect.types.direct_connect_gateway_association_proposal._deserialize_aws_json_1_1(
                data["directConnectGatewayAssociationProposal"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(
    data: dict,
) -> DeleteDirectConnectGatewayAssociationProposalResult:
    out: DeleteDirectConnectGatewayAssociationProposalResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGatewayAssociationProposal") is not None:
        import capo_direct_connect.types.direct_connect_gateway_association_proposal

        out["direct_connect_gateway_association_proposal"] = (
            capo_direct_connect.types.direct_connect_gateway_association_proposal._deserialize_cbor(
                data["directConnectGatewayAssociationProposal"]
            )
        )
    return out
