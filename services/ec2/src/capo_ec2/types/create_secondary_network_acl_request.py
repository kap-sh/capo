"""Generated from Smithy shape ``com.amazonaws.ec2#CreateSecondaryNetworkAclRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.secondary_network_acl_address_type
    import capo_ec2.types.secondary_network_id
    import capo_ec2.types.string
    import capo_ec2.types.tag_specification_list


class CreateSecondaryNetworkAclRequest(TypedDict, closed=True):
    address_type: NotRequired[
        "capo_ec2.types.secondary_network_acl_address_type.SecondaryNetworkAclAddressType"
    ]
    """<p>The address family of the secondary network ACL.</p>"""
    client_token: NotRequired["capo_ec2.types.string.String"]
    """<p>Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more information, see <a href="https://docs.aws.amazon.com/ec2/latest/devguide/ec2-api-idempotency.html">Ensure Idempotency</a>.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    secondary_network_id: NotRequired[
        "capo_ec2.types.secondary_network_id.SecondaryNetworkId"
    ]
    """<p>The ID of the secondary network in which to create the secondary network ACL.</p>"""
    tag_specifications: NotRequired[
        "capo_ec2.types.tag_specification_list.TagSpecificationList"
    ]
    """<p>The tags to assign to the secondary network ACL.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CreateSecondaryNetworkAclRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "address_type" in value:
        import capo_ec2.types.secondary_network_acl_address_type

        capo_ec2.types.secondary_network_acl_address_type._serialize_ec2_query(
            value["address_type"], pairs, f"{key_prefix}AddressType"
        )
    if "client_token" in value:
        pairs.append((f"{key_prefix}ClientToken", str(value["client_token"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "secondary_network_id" in value:
        pairs.append(
            (f"{key_prefix}SecondaryNetworkId", str(value["secondary_network_id"]))
        )
    if "tag_specifications" in value:
        import capo_ec2.types.tag_specification_list

        capo_ec2.types.tag_specification_list._serialize_ec2_query(
            value["tag_specifications"], pairs, f"{key_prefix}TagSpecification"
        )
