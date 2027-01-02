"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeTrafficMirrorFiltersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.filter_list
    import capo_ec2.types.next_token
    import capo_ec2.types.traffic_mirror_filter_id_list
    import capo_ec2.types.traffic_mirroring_max_results


class DescribeTrafficMirrorFiltersRequest(TypedDict, closed=True):
    traffic_mirror_filter_ids: NotRequired[
        "capo_ec2.types.traffic_mirror_filter_id_list.TrafficMirrorFilterIdList"
    ]
    """<p>The ID of the Traffic Mirror filter.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>One or more filters. The possible values are:</p> <ul> <li> <p> <code>description</code>: The Traffic Mirror filter description.</p> </li> <li> <p> <code>traffic-mirror-filter-id</code>: The ID of the Traffic Mirror filter.</p> </li> </ul>"""
    max_results: NotRequired[
        "capo_ec2.types.traffic_mirroring_max_results.TrafficMirroringMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeTrafficMirrorFiltersRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "traffic_mirror_filter_ids" in value:
        import capo_ec2.types.traffic_mirror_filter_id_list

        capo_ec2.types.traffic_mirror_filter_id_list._serialize_ec2_query(
            value["traffic_mirror_filter_ids"],
            pairs,
            f"{key_prefix}TrafficMirrorFilterId",
        )
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
