"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInterfacePermissionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.describe_network_interface_permissions_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.network_interface_permission_id_list
    import capo_ec2.types.string


class DescribeNetworkInterfacePermissionsRequest(TypedDict, closed=True):
    network_interface_permission_ids: NotRequired[
        "capo_ec2.types.network_interface_permission_id_list.NetworkInterfacePermissionIdList"
    ]
    """<p>The network interface permission IDs.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>One or more filters.</p> <ul> <li> <p> <code>network-interface-permission.network-interface-permission-id</code> - The ID of the permission.</p> </li> <li> <p> <code>network-interface-permission.network-interface-id</code> - The ID of the network interface.</p> </li> <li> <p> <code>network-interface-permission.aws-account-id</code> - The Amazon Web Services account ID.</p> </li> <li> <p> <code>network-interface-permission.aws-service</code> - The Amazon Web Services service.</p> </li> <li> <p> <code>network-interface-permission.permission</code> - The type of permission (<code>INSTANCE-ATTACH</code> | <code>EIP-ASSOCIATE</code>).</p> </li> </ul>"""
    next_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The token returned from a previous paginated request. Pagination continues from the end of the items returned by the previous request.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_network_interface_permissions_max_results.DescribeNetworkInterfacePermissionsMaxResults"
    ]
    """<p>The maximum number of items to return for this request. To get the next page of items, make another request with the token returned in the output. If this parameter is not specified, up to 50 results are returned by default. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Query-Requests.html#api-pagination">Pagination</a>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeNetworkInterfacePermissionsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "network_interface_permission_ids" in value:
        import capo_ec2.types.network_interface_permission_id_list

        capo_ec2.types.network_interface_permission_id_list._serialize_ec2_query(
            value["network_interface_permission_ids"],
            pairs,
            f"{key_prefix}NetworkInterfacePermissionId",
        )
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
