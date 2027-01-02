"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeNetworkInsightsAccessScopeAnalysesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.filter_list
    import capo_ec2.types.millisecond_date_time
    import capo_ec2.types.network_insights_access_scope_analysis_id_list
    import capo_ec2.types.network_insights_access_scope_id
    import capo_ec2.types.network_insights_max_results
    import capo_ec2.types.next_token


class DescribeNetworkInsightsAccessScopeAnalysesRequest(TypedDict, closed=True):
    network_insights_access_scope_analysis_ids: NotRequired[
        "capo_ec2.types.network_insights_access_scope_analysis_id_list.NetworkInsightsAccessScopeAnalysisIdList"
    ]
    """<p>The IDs of the Network Access Scope analyses.</p>"""
    network_insights_access_scope_id: NotRequired[
        "capo_ec2.types.network_insights_access_scope_id.NetworkInsightsAccessScopeId"
    ]
    """<p>The ID of the Network Access Scope.</p>"""
    analysis_start_time_begin: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>Filters the results based on the start time. The analysis must have started on or after this time.</p>"""
    analysis_start_time_end: NotRequired[
        "capo_ec2.types.millisecond_date_time.MillisecondDateTime"
    ]
    """<p>Filters the results based on the start time. The analysis must have started on or before this time.</p>"""
    filters: NotRequired["capo_ec2.types.filter_list.FilterList"]
    """<p>There are no supported filters.</p>"""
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
    value: DescribeNetworkInsightsAccessScopeAnalysesRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "network_insights_access_scope_analysis_ids" in value:
        import capo_ec2.types.network_insights_access_scope_analysis_id_list

        capo_ec2.types.network_insights_access_scope_analysis_id_list._serialize_ec2_query(
            value["network_insights_access_scope_analysis_ids"],
            pairs,
            f"{key_prefix}NetworkInsightsAccessScopeAnalysisId",
        )
    if "network_insights_access_scope_id" in value:
        pairs.append(
            (
                f"{key_prefix}NetworkInsightsAccessScopeId",
                str(value["network_insights_access_scope_id"]),
            )
        )
    if "analysis_start_time_begin" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["analysis_start_time_begin"],
            pairs,
            f"{key_prefix}AnalysisStartTimeBegin",
        )
    if "analysis_start_time_end" in value:
        import capo_ec2.types.millisecond_date_time

        capo_ec2.types.millisecond_date_time._serialize_ec2_query(
            value["analysis_start_time_end"], pairs, f"{key_prefix}AnalysisStartTimeEnd"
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
