"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListServersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.group_ids
    import capo_migrationhubstrategy.types.max_result
    import capo_migrationhubstrategy.types.next_token
    import capo_migrationhubstrategy.types.server_criteria
    import capo_migrationhubstrategy.types.sort_order
    import capo_migrationhubstrategy.types.string


class ListServersRequest(TypedDict, closed=True):
    server_criteria: NotRequired[
        "capo_migrationhubstrategy.types.server_criteria.ServerCriteria"
    ]
    """<p> Criteria for filtering servers. </p>"""
    filter_value: NotRequired["capo_migrationhubstrategy.types.string.String"]
    """<p> Specifies the filter value, which is based on the type of server criteria. For example, if <code>serverCriteria</code> is <code>OS_NAME</code>, and the <code>filterValue</code> is equal to <code>WindowsServer</code>, then <code>ListServers</code> returns all of the servers matching the OS name <code>WindowsServer</code>. </p>"""
    sort: NotRequired["capo_migrationhubstrategy.types.sort_order.SortOrder"]
    """<p> Specifies whether to sort by ascending (<code>ASC</code>) or descending (<code>DESC</code>) order. </p>"""
    group_id_filter: NotRequired["capo_migrationhubstrategy.types.group_ids.GroupIds"]
    """<p> Specifies the group ID to filter on. </p>"""
    next_token: NotRequired["capo_migrationhubstrategy.types.next_token.NextToken"]
    """<p> The token from a previous call that you use to retrieve the next set of results. For example, if a previous call to this action returned 100 items, but you set <code>maxResults</code> to 10. You'll receive a set of 10 results along with a token. You then use the returned token to retrieve the next set of 10. </p>"""
    max_results: NotRequired["capo_migrationhubstrategy.types.max_result.MaxResult"]
    """<p> The maximum number of items to include in the response. The maximum value is 100. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListServersRequest) -> dict:
    out: dict = {}
    if "server_criteria" in value:
        out["serverCriteria"] = value["server_criteria"]
    if "filter_value" in value:
        out["filterValue"] = value["filter_value"]
    if "sort" in value:
        out["sort"] = value["sort"]
    if "group_id_filter" in value:
        import capo_migrationhubstrategy.types.group_ids

        out["groupIdFilter"] = (
            capo_migrationhubstrategy.types.group_ids._serialize_json(
                value["group_id_filter"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out
