"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ProspectingFromEngagementTaskSort``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.prospecting_from_engagement_task_sort_name
    import capo_partnercentral_selling.types.sort_order


class ProspectingFromEngagementTaskSort(TypedDict, closed=True):
    sort_order: "capo_partnercentral_selling.types.sort_order.SortOrder"
    """<p>The direction in which to sort the results. Use <code>ASCENDING</code> to return the smallest or earliest values first, or <code>DESCENDING</code> to return the largest or most recent values first.</p>"""
    sort_by: "capo_partnercentral_selling.types.prospecting_from_engagement_task_sort_name.ProspectingFromEngagementTaskSortName"
    """<p>The field by which to sort the returned tasks. Valid values: <code>StartTime</code> (task creation timestamp), <code>TaskName</code> (alphabetically by task name), and <code>FailedEngagementCount</code> (number of failed engagements).</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ProspectingFromEngagementTaskSort) -> dict:
    out: dict = {}
    import capo_partnercentral_selling.types.sort_order

    out["SortOrder"] = (
        capo_partnercentral_selling.types.sort_order._serialize_aws_json_1_0(
            value["sort_order"]
        )
    )
    import capo_partnercentral_selling.types.prospecting_from_engagement_task_sort_name

    out["SortBy"] = (
        capo_partnercentral_selling.types.prospecting_from_engagement_task_sort_name._serialize_aws_json_1_0(
            value["sort_by"]
        )
    )
    return out
