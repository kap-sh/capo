"""Generated from Smithy shape ``com.amazonaws.gameliftstreams#VpcTransitConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gameliftstreams.types.ipv4_cidr_block_list
    import capo_gameliftstreams.types.vpc_id


class VpcTransitConfigurationResponse(TypedDict, closed=True):
    vpc_id: NotRequired["capo_gameliftstreams.types.vpc_id.VpcId"]
    """<p>The ID of the Amazon VPC that is connected to the stream group.</p>"""
    ipv4_cidr_blocks: NotRequired[
        "capo_gameliftstreams.types.ipv4_cidr_block_list.Ipv4CidrBlockList"
    ]
    """<p>The IPv4 CIDR blocks in your VPC that the stream group can access.</p>"""
    transit_gateway_id: NotRequired["str"]
    """<p>The ID of the Transit Gateway that Amazon GameLift Streams created for this VPC connection. Use this ID when creating your VPC attachment.</p>"""
    transit_gateway_resource_share_arn: NotRequired["str"]
    """<p>The ARN of the AWS Resource Access Manager resource share for the Transit Gateway. You must accept this resource share before you can create a VPC attachment.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VpcTransitConfigurationResponse:
    out: VpcTransitConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("VpcId") is not None:
        out["vpc_id"] = data["VpcId"]
    if data.get("Ipv4CidrBlocks") is not None:
        import capo_gameliftstreams.types.ipv4_cidr_block_list

        out["ipv4_cidr_blocks"] = (
            capo_gameliftstreams.types.ipv4_cidr_block_list._deserialize_json(
                data["Ipv4CidrBlocks"]
            )
        )
    if data.get("TransitGatewayId") is not None:
        out["transit_gateway_id"] = data["TransitGatewayId"]
    if data.get("TransitGatewayResourceShareArn") is not None:
        out["transit_gateway_resource_share_arn"] = data[
            "TransitGatewayResourceShareArn"
        ]
    return out
