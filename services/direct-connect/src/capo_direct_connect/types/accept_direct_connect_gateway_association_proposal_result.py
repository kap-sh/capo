"""Generated from Smithy shape ``com.amazonaws.directconnect#AcceptDirectConnectGatewayAssociationProposalResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.direct_connect_gateway_association


class AcceptDirectConnectGatewayAssociationProposalResult(TypedDict, closed=True):
    direct_connect_gateway_association: NotRequired[
        "capo_direct_connect.types.direct_connect_gateway_association.DirectConnectGatewayAssociation"
    ]
    """<p>Information about an association between a Direct Connect gateway and a virtual gateway or transit gateway.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> AcceptDirectConnectGatewayAssociationProposalResult:
    out: AcceptDirectConnectGatewayAssociationProposalResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGatewayAssociation") is not None:
        import capo_direct_connect.types.direct_connect_gateway_association

        out["direct_connect_gateway_association"] = (
            capo_direct_connect.types.direct_connect_gateway_association._deserialize_aws_json_1_1(
                data["directConnectGatewayAssociation"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(
    data: dict,
) -> AcceptDirectConnectGatewayAssociationProposalResult:
    out: AcceptDirectConnectGatewayAssociationProposalResult = {}  # type: ignore[typeddict-item]
    if data.get("directConnectGatewayAssociation") is not None:
        import capo_direct_connect.types.direct_connect_gateway_association

        out["direct_connect_gateway_association"] = (
            capo_direct_connect.types.direct_connect_gateway_association._deserialize_cbor(
                data["directConnectGatewayAssociation"]
            )
        )
    return out
