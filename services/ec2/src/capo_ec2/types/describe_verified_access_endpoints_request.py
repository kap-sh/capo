"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeVerifiedAccessEndpointsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.describe_verified_access_endpoints_max_results
    import capo_ec2.types.filter_list
    import capo_ec2.types.next_token
    import capo_ec2.types.verified_access_endpoint_id_list
    import capo_ec2.types.verified_access_group_id
    import capo_ec2.types.verified_access_instance_id


class DescribeVerifiedAccessEndpointsRequest(TypedDict, closed=True):
    verified_access_endpoint_ids: NotRequired[
        "capo_ec2.types.verified_access_endpoint_id_list.VerifiedAccessEndpointIdList"
    ]
    """<p>The ID of the Verified Access endpoint.</p>"""
    verified_access_instance_id: NotRequired[
        "capo_ec2.types.verified_access_instance_id.VerifiedAccessInstanceId"
    ]
    """<p>The ID of the Verified Access instance.</p>"""
    verified_access_group_id: NotRequired[
        "capo_ec2.types.verified_access_group_id.VerifiedAccessGroupId"
    ]
    """<p>The ID of the Verified Access group.</p>"""
    max_results: NotRequired[
        "capo_ec2.types.describe_verified_access_endpoints_max_results.DescribeVerifiedAccessEndpointsMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>One or more filters. Filter names and values are case-sensitive.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeVerifiedAccessEndpointsRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "verified_access_endpoint_ids" in value:
        import capo_ec2.types.verified_access_endpoint_id_list

        capo_ec2.types.verified_access_endpoint_id_list._serialize_ec2_query(
            value["verified_access_endpoint_ids"],
            pairs,
            f"{key_prefix}VerifiedAccessEndpointId",
        )
    if "verified_access_instance_id" in value:
        pairs.append(
            (
                f"{key_prefix}VerifiedAccessInstanceId",
                str(value["verified_access_instance_id"]),
            )
        )
    if "verified_access_group_id" in value:
        pairs.append(
            (
                f"{key_prefix}VerifiedAccessGroupId",
                str(value["verified_access_group_id"]),
            )
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
