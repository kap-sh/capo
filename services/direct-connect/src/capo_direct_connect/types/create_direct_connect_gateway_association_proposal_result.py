"""Generated from Smithy shape ``com.amazonaws.directconnect#CreateDirectConnectGatewayAssociationProposalResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_association_proposal


class CreateDirectConnectGatewayAssociationProposalResult(TypedDict, closed=True):
    direct_connect_gateway_association_proposal: NotRequired[
        "capo_direct_connect.types.direct_connect_gateway_association_proposal.DirectConnectGatewayAssociationProposal"
    ]
    """<p>Information about the Direct Connect gateway proposal.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> CreateDirectConnectGatewayAssociationProposalResult:
    out: CreateDirectConnectGatewayAssociationProposalResult = {}  # type: ignore[typeddict-item]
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
) -> CreateDirectConnectGatewayAssociationProposalResult:
    out: CreateDirectConnectGatewayAssociationProposalResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGatewayAssociationProposal") is not None:
        import capo_direct_connect.types.direct_connect_gateway_association_proposal

        out["direct_connect_gateway_association_proposal"] = (
            capo_direct_connect.types.direct_connect_gateway_association_proposal._deserialize_cbor(
                data["directConnectGatewayAssociationProposal"]
            )
        )
    return out
