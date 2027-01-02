"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInsightsAnalysesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.filter_list
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.network_insights_analysis_id_list
    import capo_ec2.types.network_insights_max_results
    import capo_ec2.types.network_insights_path_id
    import capo_ec2.types.next_token


class DescribeNetworkInsightsAnalysesRequest(TypedDict, closed=True):
    network_insights_analysis_ids: NotRequired[
        "capo_ec2.types.network_insights_analysis_id_list.NetworkInsightsAnalysisIdList"
    ]
    """<p>The ID of the network insights analyses. You must specify either analysis IDs or a path ID.</p>"""
    network_insights_path_id: NotRequired[
        "capo_ec2.types.network_insights_path_id.NetworkInsightsPathId"
    ]
    """<p>The ID of the path. You must specify either a path ID or analysis IDs.</p>"""
    analysis_start_time: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The time when the network insights analyses started.</p>"""
    analysis_end_time: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>The time when the network insights analyses ended.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>The filters. The following are the possible values:</p> <ul> <li> <p>path-found - A Boolean value that indicates whether a feasible path is found.</p> </li> <li> <p>status - The status of the analysis (running | succeeded | failed).</p> </li> </ul>"""
    max_results: NotRequired[
        "capo_ec2.types.network_insights_max_results.NetworkInsightsMaxResults"
    ]
    """<p>The maximum number of results to return with a single call. To retrieve the remaining results, make another call with the returned <code>nextToken</code> value.</p>"""
    dry_run: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Checks whether you have the required permissions for the action, without actually making the request, and provides an error response. If you have the required permissions, the error response is <code>DryRunOperation</code>. Otherwise, it is <code>UnauthorizedOperation</code>.</p>"""
    next_token: NotRequired["capo_ec2.types.next_token.NextToken"]
    """<p>The token for the next page of results.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DescribeNetworkInsightsAnalysesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "network_insights_analysis_ids" in value:
        import capo_ec2.types.network_insights_analysis_id_list

        capo_ec2.types.network_insights_analysis_id_list._serialize_ec2_query(
            value["network_insights_analysis_ids"],
            pairs,
            f"{key_prefix}NetworkInsightsAnalysisId",
        )
    if "network_insights_path_id" in value:
        pairs.append(
            (
                f"{key_prefix}NetworkInsightsPathId",
                str(value["network_insights_path_id"]),
            )
        )
    if "analysis_start_time" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["analysis_start_time"], pairs, f"{key_prefix}AnalysisStartTime"
        )
    if "analysis_end_time" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["analysis_end_time"], pairs, f"{key_prefix}AnalysisEndTime"
        )
    if "filters" in value:
        import capo_ec2.types.filter_list

        capo_ec2.types.filter_list._serialize_ec2_query(
            value["filters"], pairs, f"{key_prefix}Filter"
        )
    if "max_results" in value:
        pairs.append((f"{key_prefix}MaxResults", str(value["max_results"])))
    if "dry_run" in value:
        pairs.append((f"{key_prefix}DryRun", "true" if value["dry_run"] else "false"))
    if "next_token" in value:
        pairs.append((f"{key_prefix}NextToken", str(value["next_token"])))
