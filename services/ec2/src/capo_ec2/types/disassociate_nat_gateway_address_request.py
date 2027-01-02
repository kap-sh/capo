"""Generated from Smithy shape ``com.amazonaws.ec2#DisassociateNatGatewayAddressRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.drain_seconds
    import capo_ec2.types.eip_association_id_list
    import capo_ec2.types.nat_gateway_id


class DisassociateNatGatewayAddressRequest(TypedDict, closed=True):
    nat_gateway_id: NotRequired["capo_ec2.types.nat_gateway_id.NatGatewayId"]
    """<p>The ID of the NAT gateway.</p>"""
    association_ids: NotRequired[
        "capo_ec2.types.eip_association_id_list.EipAssociationIdList"
    ]
    """<p>The association IDs of EIPs that have been associated with the NAT gateway.</p>"""
    max_drain_duration_seconds: NotRequired["capo_ec2.types.drain_seconds.DrainSeconds"]
    """<p>The maximum amount of time to wait (in seconds) before forcibly releasing the IP addresses if connections are still in progress. Default value is 350 seconds.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DisassociateNatGatewayAddressRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "nat_gateway_id" in value:
        pairs.append((f"{key_prefix}NatGatewayId", str(value["nat_gateway_id"])))
    if "association_ids" in value:
        import capo_ec2.types.eip_association_id_list

        capo_ec2.types.eip_association_id_list._serialize_ec2_query(
            value["association_ids"], pairs, f"{key_prefix}AssociationId"
        )
    if "max_drain_duration_seconds" in value:
        pairs.append(
            (
                f"{key_prefix}MaxDrainDurationSeconds",
                str(value["max_drain_duration_seconds"]),
            )
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
