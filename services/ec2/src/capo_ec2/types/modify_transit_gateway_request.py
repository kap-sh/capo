"""Generated from Smithy shape ``com.amazonaws.ec2#ModifyTransitGatewayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.modify_transit_gateway_options
    import capo_ec2.types.string
    import capo_ec2.types.transit_gateway_id


class ModifyTransitGatewayRequest(TypedDict, closed=True):
    transit_gateway_id: NotRequired[
        "capo_ec2.types.transit_gateway_id.TransitGatewayId"
    ]
    """<p>The ID of the transit gateway.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description for the transit gateway.</p>"""
    options: NotRequired[
        "capo_ec2.types.modify_transit_gateway_options.ModifyTransitGatewayOptions"
    ]
    """<p>The options to modify.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: ModifyTransitGatewayRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "transit_gateway_id" in value:
        pairs.append(
            (f"{key_prefix}TransitGatewayId", str(value["transit_gateway_id"]))
        )
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "options" in value:
        import capo_ec2.types.modify_transit_gateway_options

        capo_ec2.types.modify_transit_gateway_options._serialize_ec2_query(
            value["options"], pairs, f"{key_prefix}Options"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
