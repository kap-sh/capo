"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#ListEngagementByAcceptingInvitationTasksRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.engagement_invitation_identifiers
    import capo_partnercentral_selling.types.list_tasks_sort_base
    import capo_partnercentral_selling.types.opportunity_identifiers
    import capo_partnercentral_selling.types.task_identifiers
    import capo_partnercentral_selling.types.task_statuses


class ListEngagementByAcceptingInvitationTasksRequest(TypedDict, closed=True):
    max_results: NotRequired["int"]
    """<p>Use this parameter to control the number of items returned in each request, which can be useful for performance tuning and managing large result sets. </p>"""
    next_token: NotRequired["str"]
    """<p>Use this parameter for pagination when the result set spans multiple pages. This value is obtained from the NextToken field in the response of a previous call to this API. </p>"""
    sort: NotRequired[
        "capo_partnercentral_selling.types.list_tasks_sort_base.ListTasksSortBase"
    ]
    """<p> Specifies the sorting criteria for the returned results. This allows you to order the tasks based on specific attributes. </p>"""
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog related to the request. Valid values are:</p> <ul> <li> <p> AWS: Retrieves the request from the production AWS environment. </p> </li> <li> <p> Sandbox: Retrieves the request from a sandbox environment used for testing or development purposes. </p> </li> </ul>"""
    task_status: NotRequired[
        "capo_partnercentral_selling.types.task_statuses.TaskStatuses"
    ]
    """<p> Filters the tasks based on their current status. This allows you to focus on tasks in specific states. </p>"""
    opportunity_identifier: NotRequired[
        "capo_partnercentral_selling.types.opportunity_identifiers.OpportunityIdentifiers"
    ]
    """<p>Filters tasks by the identifiers of the opportunities they created or are associated with.</p>"""
    engagement_invitation_identifier: NotRequired[
        "capo_partnercentral_selling.types.engagement_invitation_identifiers.EngagementInvitationIdentifiers"
    ]
    """<p>Filters tasks by the identifiers of the engagement invitations they are processing.</p>"""
    task_identifier: NotRequired[
        "capo_partnercentral_selling.types.task_identifiers.TaskIdentifiers"
    ]
    """<p>Filters tasks by their unique identifiers. Use this when you want to retrieve information about specific tasks. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: ListEngagementByAcceptingInvitationTasksRequest,
) -> dict:
    out: dict = {}
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort" in value:
        import capo_partnercentral_selling.types.list_tasks_sort_base

        out["Sort"] = (
            capo_partnercentral_selling.types.list_tasks_sort_base._serialize_aws_json_1_0(
                value["sort"]
            )
        )
    out["Catalog"] = value["catalog"]
    if "task_status" in value:
        import capo_partnercentral_selling.types.task_statuses

        out["TaskStatus"] = (
            capo_partnercentral_selling.types.task_statuses._serialize_aws_json_1_0(
                value["task_status"]
            )
        )
    if "opportunity_identifier" in value:
        import capo_partnercentral_selling.types.opportunity_identifiers

        out["OpportunityIdentifier"] = (
            capo_partnercentral_selling.types.opportunity_identifiers._serialize_aws_json_1_0(
                value["opportunity_identifier"]
            )
        )
    if "engagement_invitation_identifier" in value:
        import capo_partnercentral_selling.types.engagement_invitation_identifiers

        out["EngagementInvitationIdentifier"] = (
            capo_partnercentral_selling.types.engagement_invitation_identifiers._serialize_aws_json_1_0(
                value["engagement_invitation_identifier"]
            )
        )
    if "task_identifier" in value:
        import capo_partnercentral_selling.types.task_identifiers

        out["TaskIdentifier"] = (
            capo_partnercentral_selling.types.task_identifiers._serialize_aws_json_1_0(
                value["task_identifier"]
            )
        )
    return out
