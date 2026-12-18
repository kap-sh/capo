"""Generated from Smithy shape ``com.amazonaws.datazone#ListSubscriptionsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.group_profile_id
    import capo_datazone.types.iam_principal_arn
    import capo_datazone.types.listing_id
    import capo_datazone.types.max_results
    import capo_datazone.types.pagination_token
    import capo_datazone.types.project_id
    import capo_datazone.types.sort_key
    import capo_datazone.types.sort_order
    import capo_datazone.types.subscription_request_id
    import capo_datazone.types.subscription_status
    import capo_datazone.types.user_profile_id


class ListSubscriptionsInput(TypedDict, closed=True):
    domain_identifier: "capo_datazone.types.domain_id.DomainId"
    """<p>The identifier of the Amazon DataZone domain.</p>"""
    subscription_request_identifier: NotRequired[
        "capo_datazone.types.subscription_request_id.SubscriptionRequestId"
    ]
    """<p>The identifier of the subscription request for the subscriptions that you want to list.</p>"""
    status: NotRequired["capo_datazone.types.subscription_status.SubscriptionStatus"]
    """<p>The status of the subscriptions that you want to list.</p> <note> <p>This is not a required parameter, but if not provided, by default, Amazon DataZone returns only <code>APPROVED</code> subscriptions. </p> </note>"""
    subscribed_listing_id: NotRequired["capo_datazone.types.listing_id.ListingId"]
    """<p>The identifier of the subscribed listing for the subscriptions that you want to list.</p>"""
    owning_project_id: NotRequired["capo_datazone.types.project_id.ProjectId"]
    """<p>The identifier of the owning project.</p>"""
    owning_iam_principal_arn: NotRequired[
        "capo_datazone.types.iam_principal_arn.IamPrincipalArn"
    ]
    """<p>The ARN of the owning IAM principal.</p>"""
    owning_user_id: NotRequired["capo_datazone.types.user_profile_id.UserProfileId"]
    """<p>The ID of the owning user.</p>"""
    owning_group_id: NotRequired["capo_datazone.types.group_profile_id.GroupProfileId"]
    """<p>The ID of the owning group.</p>"""
    approver_project_id: NotRequired["capo_datazone.types.project_id.ProjectId"]
    """<p>The identifier of the project for the subscription's approver.</p>"""
    requester_id: NotRequired["capo_datazone.types.user_profile_id.UserProfileId"]
    """<p>The identifier of the user who submitted the originating subscription request. Use this parameter to list subscriptions that the caller submitted, either for themselves or on behalf of a group.</p>"""
    sort_by: NotRequired["capo_datazone.types.sort_key.SortKey"]
    """<p>Specifies the way in which the results of this action are to be sorted.</p>"""
    sort_order: NotRequired["capo_datazone.types.sort_order.SortOrder"]
    """<p>Specifies the sort order for the results of this action.</p>"""
    max_results: NotRequired["capo_datazone.types.max_results.MaxResults"]
    """<p>The maximum number of subscriptions to return in a single call to <code>ListSubscriptions</code>. When the number of subscriptions to be listed is greater than the value of <code>MaxResults</code>, the response contains a <code>NextToken</code> value that you can use in a subsequent call to <code>ListSubscriptions</code> to list the next set of Subscriptions. </p>"""
    next_token: NotRequired["capo_datazone.types.pagination_token.PaginationToken"]
    """<p>When the number of subscriptions is greater than the default value for the <code>MaxResults</code> parameter, or if you explicitly specify a value for <code>MaxResults</code> that is less than the number of subscriptions, the response includes a pagination token named <code>NextToken</code>. You can specify this <code>NextToken</code> value in a subsequent call to <code>ListSubscriptions</code> to list the next set of subscriptions.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListSubscriptionsInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListSubscriptionsInput:
    out: ListSubscriptionsInput = {}  # type: ignore[typeddict-item]
    if data.get("domainIdentifier") is not None:
        out["domain_identifier"] = data["domainIdentifier"]
    else:
        out["domain_identifier"] = ""
    if data.get("subscriptionRequestIdentifier") is not None:
        out["subscription_request_identifier"] = data["subscriptionRequestIdentifier"]
    if data.get("status") is not None:
        import capo_datazone.types.subscription_status

        out["status"] = capo_datazone.types.subscription_status.deserialize_json(
            data["status"]
        )
    if data.get("subscribedListingId") is not None:
        out["subscribed_listing_id"] = data["subscribedListingId"]
    if data.get("owningProjectId") is not None:
        out["owning_project_id"] = data["owningProjectId"]
    if data.get("owningIamPrincipalArn") is not None:
        out["owning_iam_principal_arn"] = data["owningIamPrincipalArn"]
    if data.get("owningUserId") is not None:
        out["owning_user_id"] = data["owningUserId"]
    if data.get("owningGroupId") is not None:
        out["owning_group_id"] = data["owningGroupId"]
    if data.get("approverProjectId") is not None:
        out["approver_project_id"] = data["approverProjectId"]
    if data.get("requesterId") is not None:
        out["requester_id"] = data["requesterId"]
    if data.get("sortBy") is not None:
        import capo_datazone.types.sort_key

        out["sort_by"] = capo_datazone.types.sort_key.deserialize_json(data["sortBy"])
    if data.get("sortOrder") is not None:
        import capo_datazone.types.sort_order

        out["sort_order"] = capo_datazone.types.sort_order.deserialize_json(
            data["sortOrder"]
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
